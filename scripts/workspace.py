"""Resolve local checkout paths without changing repository identity."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit


def normalize(remote):
    remote = remote.strip()
    scp_url = re.fullmatch(r"[^@]+@([^:]+):(.+)", remote)
    if scp_url:
        scheme, host, path = "ssh", scp_url.group(1), scp_url.group(2)
    else:
        url = urlsplit(remote)
        if url.scheme not in ("https", "ssh") or not url.hostname:
            return ""
        scheme, host, path = url.scheme, url.hostname, url.path.lstrip("/")

    if scheme == "ssh":
        host = effective_ssh_hostname(host)
    if not host or not path:
        return ""
    return (host + "/" + path).lower().rstrip("/").removesuffix(".git")


def effective_ssh_hostname(host):
    """Resolve an SSH config alias, then compare its canonical host strictly."""
    host = host.lower().rstrip(".")
    if host == "github.com":
        return host
    try:
        result = subprocess.run(
            ["ssh", "-G", host],
            env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
            capture_output=True, text=True, timeout=2,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    if result.returncode != 0:
        return ""
    for line in result.stdout.splitlines():
        key, _, value = line.partition(" ")
        if key.lower() == "hostname" and value.strip():
            return value.strip().lower().rstrip(".")
    return ""


def origin(path):
    # Isolate Git from the invoking hook's checkout, including linked worktrees.
    result = subprocess.run(
        ["git", "-C", str(path), "config", "--local", "--get", "remote.origin.url"],
        env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
        capture_output=True, text=True, timeout=3,
    )
    return normalize(result.stdout) if result.returncode == 0 else ""


@dataclass(frozen=True)
class Repository:
    role: str
    path: Path
    remote: str

    def status(self):
        if not self.path.exists():
            return "missing"
        if not (self.path / ".git").exists():
            return "not a checkout"
        return "ok" if origin(self.path) == self.remote else "wrong or missing origin"


def config(file):
    data = json.loads(file.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or set(data) - {"workspaceRoot", "repositories"}:
        raise ValueError(f"Invalid workspace configuration in {file}")
    if not isinstance(data.get("repositories", {}), dict):
        raise ValueError(f"Expected repositories object in {file}")
    return data


def resolve(base, value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expected a nonempty path string")
    return (base / Path(value).expanduser()).resolve()


def load(brain):
    brain = brain.resolve()
    defaults = config(brain / "workspace.json")
    file = brain / "workspace.local.json"
    local = config(file) if file.exists() else {}
    root = resolve(brain, local.get("workspaceRoot", defaults.get("workspaceRoot")))
    paths = {**defaults.get("repositories", {}), **local.get("repositories", {})}
    if paths.get("brain") != ".":
        raise ValueError("brain must always be the current checkout (.)")

    table = (brain / "CORE/SOURCE_OF_TRUTH.md").read_text(encoding="utf-8")
    table = table.split("## Sibling Repository Layout", 1)[-1].split("\n## ", 1)[0]
    repos = {}
    for line in table.splitlines():
        if not line.startswith("| `"):
            continue
        cells = [cell.strip().strip("`") for cell in line.strip("|").split("|")]
        role, key, remote = cells[:3]
        if key not in paths or key in repos or not normalize(remote):
            raise ValueError(f"Invalid or missing repository mapping for {key}")
        path = brain if key == "brain" else resolve(root, paths[key])
        if any(repo.path == path for repo in repos.values()):
            raise ValueError(f"Duplicate checkout path for {key}")
        repos[key] = Repository(role, path, normalize(remote))
    if set(paths) != set(repos):
        raise ValueError(f"Unknown repository keys: {sorted(set(paths) - set(repos))}")
    return root, repos


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("key", nargs="?", help="Print one verified checkout path")
    args = parser.parse_args()
    try:
        _, repos = load(Path(__file__).resolve().parents[1])
        if args.key:
            if args.key not in repos:
                parser.error(f"Unknown repository {args.key}")
            repo = repos[args.key]
            status = repo.status()
            if status != "ok":
                parser.error(f"{args.key}: {status} at {repo.path}")
            print(repo.path)
        else:
            for key, repo in repos.items():
                print(f"{key:10} {repo.status():24} {repo.path}")
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
