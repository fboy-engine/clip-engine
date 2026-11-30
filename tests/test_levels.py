import os, subprocess, sys, unittest


class Levels(unittest.TestCase):
    def run_py(self, lvl):
        env = dict(os.environ, GATE_LEVEL=lvl)
        code = "from clip_engine import captions_verify as c, render_clip as r, grade_checks as g; print(c.MIN_COVERAGE, r.TRACK_GATE_PCT, g.SUBJECT_MIN_PCT)"
        return subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True).stdout.split()

    def test_levels_only_loosen_quality_numbers(self):
        self.assertEqual(self.run_py("0"), ["0.8", "78.0", "90.0"])
        self.assertEqual(self.run_py("3"), ["0.55", "60.0", "75.0"])
        self.assertEqual(self.run_py("5"), ["0.45", "50.0", "65.0"])
        self.assertEqual(self.run_py("7"), ["0.35", "40.0", "55.0"])
        self.assertEqual(self.run_py("9"), ["0.35", "40.0", "55.0"])
