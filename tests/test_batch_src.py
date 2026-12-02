import os, subprocess, sys, unittest

CODE = "import clip_engine.batch as b; print(b.VOD, b.VOD_LEN, b.SECTIONS[0], b.SECTIONS[-1], b.DONE_FILE, b.PASS_FILE)"


def run(env):
    e = dict(os.environ, **env)
    return subprocess.run([sys.executable, "-c", CODE], env=e, capture_output=True, text=True)


class OtherStream(unittest.TestCase):
    def test_first_stream_is_unchanged(self):
        r = run({"BATCH_SRC": "", "BATCH_LEN": ""})
        self.assertIn("2934045907 3772", r.stdout)
        self.assertIn("batch_pass.json", r.stdout)

    def test_other_stream_has_its_own_sections_and_records(self):
        r = run({"BATCH_SRC": "2932652958", "BATCH_LEN": "10500"})
        self.assertIn("videos/2932652958 10500 (0, 600) (10200, 10500)", r.stdout)
        self.assertIn("batch_done_v2932652958.json", r.stdout)
        self.assertIn("batch_pass_v2932652958.json", r.stdout)

    def test_other_stream_needs_its_length(self):
        self.assertNotEqual(run({"BATCH_SRC": "2932652958", "BATCH_LEN": ""}).returncode, 0)


if __name__ == "__main__":
    unittest.main()
