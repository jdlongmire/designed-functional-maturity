"""Compare canonical and compatibility CLI output for every existing control."""
import subprocess
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
CONTROLS = ROOT / "cosmological-model/04-computational-implementation/controls"
class LauncherTests(unittest.TestCase):
    def test_controls(self):
        for script in sorted(CONTROLS.glob("*.py")):
            with self.subTest(script=script.name):
                canonical = subprocess.check_output([sys.executable, str(script)], cwd=ROOT, timeout=120)
                legacy = subprocess.check_output([sys.executable, str(ROOT / "work-packages/WP-029" / script.name)], cwd=ROOT, timeout=120)
                self.assertEqual(canonical, legacy)
if __name__ == "__main__":
    unittest.main()
