import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bazarify_context_hook as hook
import workspace


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="workspace test ")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.brain = self.root / "brain"
        for name in ("workspace.json", "CORE/SOURCE_OF_TRUTH.md", "AGENTS.md",
                     "scripts/workspace.py"):
            target = self.brain / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(Path(__file__).resolve().parents[1] / name, target)
        self.checkout(self.brain, "git@github.com:susantp/bazarify-ai-ws.git")

    def checkout(self, path, remote):
        subprocess.run(["git", "init", "-q", str(path)], check=True)
        subprocess.run(["git", "-C", str(path), "remote", "add", "origin", remote],
                       check=True)

    def test_existing_and_new_layouts(self):
        backend = self.root / "src/backend"
        self.checkout(backend, "https://github.com/susantp/ecommerce.git")
        for name in ("brain", "bazarify-ai-ws"):
            if self.brain.name != name:
                self.brain = self.brain.rename(self.root / name)
            self.assertEqual(hook._find_brain_root([backend], None), self.brain)
            self.assertEqual(hook._bootstrap(self.brain, [backend])[0], "backend")
            self.assertEqual(hook._bootstrap(self.brain, [self.root])[0], "workspace")
            root, repos = workspace.load(self.brain)
            self.assertEqual(root, self.root)
            for key in ("vendor", "mobile", "consumer"):
                self.assertEqual(repos[key].path, root / "src" / key)
            self.assertEqual(repos["infra"].path, root / "infra")
            self.assertEqual(repos["brain"].path, self.brain)

    def test_override(self):
        override = {"workspaceRoot": "../projects", "repositories": {"backend": "../api"}}
        (self.brain / "workspace.local.json").write_text(json.dumps(override))
        _, repos = workspace.load(self.brain)
        self.assertEqual(repos["backend"].path, self.root / "api")
        self.assertEqual(repos["infra"].path, self.root / "projects/infra")
        self.assertEqual(repos["brain"].path, self.brain)

    def test_ssh_alias_normalizes_to_effective_github_host(self):
        result = SimpleNamespace(returncode=0, stdout="hostname github.com\n")
        with patch.object(workspace.subprocess, "run", return_value=result) as run:
            remote = workspace.normalize("git@gh-susantp:susantp/bazarify-ai-ws.git")
        self.assertEqual(remote, "github.com/susantp/bazarify-ai-ws")
        self.assertEqual(run.call_args.args[0], ["ssh", "-G", "gh-susantp"])

    def test_ssh_alias_to_other_host_does_not_match_canonical_github_origin(self):
        result = SimpleNamespace(returncode=0, stdout="hostname gitlab.example\n")
        with patch.object(workspace.subprocess, "run", return_value=result):
            remote = workspace.normalize("git@gh-susantp:susantp/bazarify-ai-ws.git")
        self.assertNotEqual(remote, "github.com/susantp/bazarify-ai-ws")

    def test_ssh_alias_resolution_failure_is_not_accepted(self):
        result = SimpleNamespace(returncode=255, stdout="")
        with patch.object(workspace.subprocess, "run", return_value=result):
            self.assertEqual(
                workspace.normalize("git@unresolved:susantp/bazarify-ai-ws.git"), ""
            )

    def test_reject_invalid_override(self):
        for key, value in (("unknown", "api"), ("backend", "infra"), ("brain", "..")):
            (self.brain / "workspace.local.json").write_text(
                json.dumps({"repositories": {key: value}}))
            with self.assertRaises(ValueError):
                workspace.load(self.brain)

    def test_missing_and_wrong_checkout(self):
        _, repos = workspace.load(self.brain)
        repo = repos["backend"]
        self.assertEqual(repo.status(), "missing")
        self.checkout(repo.path, "ssh://git@github.com/other/ecommerce.git")
        role, inventory = hook._bootstrap(self.brain, [repo.path, self.root])
        self.assertEqual(role, "BLOCKED (backend)")
        self.assertIn("backend [wrong or missing origin] src/backend", inventory)
        result = subprocess.run([sys.executable, str(self.brain / "scripts/workspace.py"),
                                 "backend"], capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, b"")
        self.assertIn(b"wrong or missing origin", result.stderr)

    def test_no_alternative_checkout_even_with_matching_origin(self):
        other = self.root / "ecommerce"
        self.checkout(other, "git@github.com:susantp/ecommerce.git")
        self.assertEqual(hook._bootstrap(self.brain, [other, self.root]), (None, ""))
        _, inventory = hook._bootstrap(self.brain, [self.brain])
        self.assertIn("backend [missing] src/backend", inventory)
        self.assertNotIn("ecommerce", inventory)
        override = {"repositories": {"backend": "ecommerce"}}
        (self.brain / "workspace.local.json").write_text(json.dumps(override))
        role, inventory = hook._bootstrap(self.brain, [other])
        self.assertEqual(role, "backend")
        self.assertIn("backend [ok] ecommerce", inventory)

    def test_session_inventory(self):
        role, inventory = hook._bootstrap(self.brain, [self.brain])
        for host, event, source in (
            ("codex", "SessionStart", "startup"),
            ("codex", "SessionStart", "compact"),
            ("codex", "SubagentStart", ""),
            ("claude", "SessionStart", "resume"),
            ("cursor", "sessionStart", ""),
        ):
            output = hook.build_hook_output(
                host, {"hook_event_name": event, "source": source},
                str(self.brain), role, inventory)
            self.assertIn("Never search for or substitute another checkout", output)
            self.assertIn("brain [ok] brain", output)
            self.assertEqual(output.count("[missing]"), 5)
