import os, subprocess, sys, tempfile, unittest
from pathlib import Path

import main


class RamenTest(unittest.TestCase):
    def test_shape(self):
        main.validate(main.ENTRY)
        main.check_steps(main.ENTRY)
        self.assertLessEqual(len(main.ENTRY), main.LIMIT)
        self.assertEqual(main.ENTRY.count("."), 1)

    def test_rejects_over_limit(self):
        with self.assertRaises(ValueError):
            main.validate("x" * (main.LIMIT + 1) + ".")

    def test_writes_entry(self):
        with tempfile.TemporaryDirectory() as d:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": d}
            r = subprocess.run([sys.executable, "main.py"],
                               cwd=Path(__file__).parent, env=env,
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(r.stdout, main.ENTRY + "\n")
            self.assertEqual((Path(d) / "entry.txt").read_text(encoding="utf-8"),
                             main.ENTRY + "\n")


if __name__ == "__main__":
    unittest.main()
