"""Packaging metadata checks that a last-key-wins JSON parser cannot see.

``.claude-plugin/plugin.json`` once carried two ``description`` and two
``author`` keys. Every loader kept the last pair without a warning, and only
``generate-plugin-manifest.js --check`` (not run in CI at the time) noticed.
"""
import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
             ".codex-plugin/plugin.json", ".agents/plugins/marketplace.json",
             "hooks/hooks.json")
COPYRIGHT = "Copyright (c) 2026 Peter Bamuhigire / Chwezi Core Systems"


def reject_duplicate_keys(pairs):
    keys = [key for key, _ in pairs]
    repeated = sorted({key for key in keys if keys.count(key) > 1})
    if repeated:
        raise ValueError(f"duplicate JSON keys: {repeated}")
    return dict(pairs)


def load(relative):
    text = (ROOT / relative).read_text(encoding="utf-8-sig")
    return json.loads(text, object_pairs_hook=reject_duplicate_keys)


class ManifestTests(unittest.TestCase):
    def test_manifests_have_no_duplicate_keys(self):
        for relative in MANIFESTS:
            with self.subTest(relative):
                self.assertIsInstance(load(relative), dict)

    def test_duplicate_key_control_is_rejected(self):
        with self.assertRaises(ValueError):
            json.loads('{"a": 1, "b": {"c": 1, "c": 2}}',
                       object_pairs_hook=reject_duplicate_keys)

    def test_declared_licence_agrees_with_the_licence_file(self):
        licence = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertTrue(licence.startswith("MIT License"))
        self.assertIn(COPYRIGHT, licence)
        self.assertEqual(load(".claude-plugin/plugin.json")["license"], "MIT")
        self.assertEqual(load(".codex-plugin/plugin.json")["license"], "MIT")
        self.assertEqual(load(".claude-plugin/marketplace.json")["plugins"][0]["license"], "MIT")

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_claude_manifest_matches_the_skill_tree(self):
        result = subprocess.run(
            [shutil.which("node"), "scripts/generate-plugin-manifest.js", "--engine", ".", "--check"],
            cwd=ROOT, capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
