"""Régression du paquet portable et de ses ressources embarquées."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("package_plugin", ROOT / "scripts/package_plugin.py")
package = importlib.util.module_from_spec(spec)
spec.loader.exec_module(package)


class Package(unittest.TestCase):
    def test_manifests_and_individual_skill_references_are_aligned(self):
        portable = json.loads((ROOT / "plugin.json").read_text())
        claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(portable["name"], claude["name"])
        self.assertEqual(portable["version"], claude["version"])
        self.assertEqual(portable["$schema"], "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json")
        interface = portable["extensions"]["com.openai"]["interface"]
        self.assertLessEqual(len(interface["shortDescription"]), 30)
        self.assertEqual(interface["category"], "Productivity")
        self.assertNotIn("mcpServers", portable)
        reference = "references/ecriture.md"
        self.assertEqual((ROOT / "skills/graphe-decisions-projet" / reference).read_bytes(),
                         (ROOT / "skills/consigner-decision" / reference).read_bytes())

    def test_archive_is_reproducible_and_runs_in_a_clean_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            first, second = directory / "first.zip", directory / "second.zip"
            package.build(first)
            package.build(second)
            self.assertEqual(hashlib.sha256(first.read_bytes()).digest(), hashlib.sha256(second.read_bytes()).digest())
            target = directory / "unpacked"
            with zipfile.ZipFile(first) as archive:
                self.assertIsNone(archive.testzip())
                names = archive.namelist()
                self.assertNotIn(".claude-plugin/marketplace.json", names)
                self.assertFalse(any("__pycache__" in name for name in names))
                self.assertIn("assets/icon.png", names)
                for name in ("consigner-decision", "graphe-decisions-projet"):
                    self.assertIn(f"skills/{name}/SKILL.md", names)
                archive.extractall(target)
            script = target / "skills/graphe-decisions-projet/scripts/build_graph.py"
            result = subprocess.run([sys.executable, "-I", str(script), str(ROOT / "examples/registre-exemple.json"),
                                     str(directory / "output"), "--date", "2026-11-26"],
                                    cwd=target, capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(result.stdout)["alertes"], [])
            self.assertTrue((directory / "output/handover.md").is_file())
            snapshot = json.loads((directory / "output/graphe.json").read_text())
            self.assertEqual(snapshot["meta"]["generateur"], "1.3.1")


if __name__ == "__main__":
    unittest.main()
