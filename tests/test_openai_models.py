"""Keep both Codex Cloud dispatch paths aligned with the product installation guide."""
from pathlib import Path
import tomllib
import unittest


PROVIDER = Path(__file__).resolve().parents[1] / "multiprovider" / "openai"


class CodexModels(unittest.TestCase):
    def test_cloud_roles(self):
        prompt = (PROVIDER / "orchestrator.md").read_text(encoding="utf-8")
        guide = (PROVIDER / "README.md").read_text(encoding="utf-8")
        self.assertIn("The parent runs as `gpt-6.3-astra`", prompt)
        for role, model in (("feature-builder", "gpt-6.2-sol"), ("pr-reviewer", "gpt-6.3-astra")):
            with self.subTest(role=role):
                profile = PROVIDER / ".codex" / "agents" / f"{role}.toml"
                agent = tomllib.loads(profile.read_text(encoding="utf-8"))
                self.assertEqual(agent["name"], role)
                self.assertEqual(agent["model"], model)
                self.assertIn(f"{role}.md", agent["developer_instructions"])
                self.assertIn(model, guide)
                self.assertIn(model, prompt)
                title = (PROVIDER / f"{role}.md").read_text(encoding="utf-8").splitlines()[0]
                self.assertIn(model.replace("-", " "),
                              title.lower().replace("-", " "))
