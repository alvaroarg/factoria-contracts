"""Check the self-contained Codex Cloud task and its two installed roles."""
from pathlib import Path
import tomllib
import unittest


PROVIDER = Path(__file__).resolve().parents[1] / "multiprovider" / "openai"
PROMPT = (PROVIDER / "01-scheduled-implement.md").read_text(encoding="utf-8")


class CodexModels(unittest.TestCase):
    def test_cloud_roles(self):
        guide = (PROVIDER / "README.md").read_text(encoding="utf-8")
        self.assertIn("main orchestrator on **gpt-6.3-astra**", PROMPT)
        for role, model in (("feature-builder", "gpt-6.2-sol"), ("pr-reviewer", "gpt-6.3-astra")):
            with self.subTest(role=role):
                profile = PROVIDER / ".codex" / "agents" / f"{role}.toml"
                agent = tomllib.loads(profile.read_text(encoding="utf-8"))
                self.assertEqual(agent["name"], role)
                self.assertEqual(agent["model"], model)
                self.assertIn("MODE=inspect", agent["developer_instructions"])
                self.assertIn("MODE=build", agent["developer_instructions"])
                self.assertIn(profile.name, guide)
                self.assertIn(model, guide)
                self.assertIn(f"{role} on **{model}**", PROMPT)
                if role == "pr-reviewer":
                    for feature in ("shell_tool", "apps", "plugins", "request_permissions_tool"):
                        self.assertFalse(agent["features"][feature])

    def test_routing_and_review(self):
        self.assertIn("Factory Engine: openai", PROMPT)
        self.assertIn("codex/<KEY>", PROMPT)
        self.assertNotIn("engine-codex", PROMPT)
        self.assertIn("In KAN only, transition to `AI Review`", PROMPT)
        self.assertIn("In PB stay in `En curso`", PROMPT)
        self.assertIn("engine-antigravity", PROMPT)
