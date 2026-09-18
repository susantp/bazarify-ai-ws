import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bazarify_context_hook as hook


BRAIN = "/workspace/brain"


class HookOutputTests(unittest.TestCase):
    def test_codex_compact_returns_nested_context_for_immediate_resume(self):
        output = hook.build_hook_output(
            "codex",
            {"hook_event_name": "SessionStart", "source": "compact"},
            BRAIN,
            "backend",
        )
        payload = json.loads(output)
        self.assertEqual(payload["hookSpecificOutput"]["hookEventName"], "SessionStart")
        self.assertIn("MEMORY/ACTIVE_CONTEXT.md", payload["hookSpecificOutput"]["additionalContext"])
        self.assertIn("CORE/CONTEXT_ROUTER.md", payload["hookSpecificOutput"]["additionalContext"])

    def test_codex_subagent_gets_scoped_brain_anchor(self):
        output = hook.build_hook_output(
            "codex",
            {"hook_event_name": "SubagentStart", "agent_type": "explore"},
            BRAIN,
            "bazzarify-vendor",
        )
        payload = json.loads(output)
        self.assertEqual(payload["hookSpecificOutput"]["hookEventName"], "SubagentStart")
        self.assertIn("assigned slice", payload["hookSpecificOutput"]["additionalContext"])

    def test_claude_compact_uses_plain_text_session_start_output(self):
        output = hook.build_hook_output(
            "claude",
            {"hook_event_name": "SessionStart", "source": "compact"},
            BRAIN,
            "brain",
        )
        self.assertIsInstance(output, str)
        self.assertFalse(output.startswith("{"))
        self.assertIn("MEMORY/ACTIVE_CONTEXT.md", output)

    def test_cursor_compact_warning_is_user_facing_not_agent_context(self):
        output = hook.build_hook_output(
            "cursor",
            {
                "hook_event_name": "preCompact",
                "context_usage_percent": 84,
                "trigger": "auto",
            },
            BRAIN,
            "backend",
        )
        payload = json.loads(output)
        self.assertIn("84%", payload["user_message"])
        self.assertNotIn("additional_context", payload)

    def test_cursor_session_start_uses_native_context_key(self):
        output = hook.build_hook_output(
            "cursor",
            {"hook_event_name": "sessionStart"},
            BRAIN,
            "bazzarify-app",
        )
        payload = json.loads(output)
        self.assertIn("additional_context", payload)

    def test_non_bazarify_work_has_no_injected_context(self):
        output = hook.build_hook_output(
            "codex",
            {"hook_event_name": "SessionStart", "source": "startup"},
            BRAIN,
            None,
        )
        self.assertIsNone(output)

    def test_unsupported_host_event_is_silent(self):
        output = hook.build_hook_output(
            "cursor",
            {"hook_event_name": "postToolUse"},
            BRAIN,
            "backend",
        )
        self.assertIsNone(output)


if __name__ == "__main__":
    unittest.main()
