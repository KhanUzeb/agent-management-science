"""Exercise the validator CLI against isolated package copies."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ValidationTests(unittest.TestCase):
    def run_validator(self, filename=None, value=None, raw=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "package"
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            if filename:
                (root / "evals" / filename).write_text(
                    raw if raw is not None else json.dumps(value), encoding="utf-8"
                )
            return subprocess.run(
                [sys.executable, str(root / "scripts/validate.py")],
                capture_output=True, text=True, check=False,
            )

    def test_package_passes(self):
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Static validation passed:", result.stdout)

    def test_malformed_evaluations_fail_cleanly(self):
        behaviors = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))
        triggers = json.loads((ROOT / "evals/triggers.json").read_text(encoding="utf-8"))
        mutations = [
            ("evals.json", None),
            ("evals.json", {}),
            ("evals.json", {**behaviors, "evals": None}),
            ("evals.json", {**behaviors, "evals": [None] * 22}),
            ("triggers.json", {}),
            ("triggers.json", [None] * 20),
        ]
        for field, value in [("id", []), ("id", True), ("prompt", 3),
                             ("expectations", "looks valid"), ("should_trigger", 1)]:
            cases = [dict(case) for case in behaviors["evals"]]
            cases[0][field] = value
            mutations.append(("evals.json", {**behaviors, "evals": cases}))
        for field, value in [("query", 3), ("should_trigger", "true")]:
            cases = [dict(case) for case in triggers]
            cases[0][field] = value
            mutations.append(("triggers.json", cases))
        for filename, value in mutations:
            with self.subTest(filename=filename, value=value):
                result = self.run_validator(filename, value)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Validation failed:", result.stderr)
                self.assertNotIn("Traceback", result.stderr)

    def test_invalid_json_fails_cleanly(self):
        for filename in ("evals.json", "triggers.json"):
            with self.subTest(filename=filename):
                result = self.run_validator(filename, raw="{")
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(filename, result.stderr)
                self.assertIn("Validation failed:", result.stderr)
                self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
