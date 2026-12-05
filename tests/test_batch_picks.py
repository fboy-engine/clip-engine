import os, subprocess, sys, json, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def run(code, **env):
    e = dict(os.environ, **env)
    return subprocess.run([sys.executable, "-c", code], cwd=ROOT, env=e, capture_output=True, text=True)

class Picks(unittest.TestCase):
    def test_windows_differ_per_level_and_stay_in_file(self):
        r = run("from clip_engine import batch as b\nws={b.pick_window({'start':138,'end':165},l,10000) for l in range(8)}\n"
                "assert len(ws)==8,ws\nassert all(a>=0 and e<=10000 for a,e in ws)\nprint(b.pick_window({'start':5,'end':20},0,100))")
        self.assertEqual(r.returncode, 0, r.stderr)
    def test_jobs_skip_passed_and_try_both_cams(self):
        code = ("from clip_engine import batch as b\npk=[{'id':'x','start':100,'end':130,'cam':'auto'},{'id':'y','start':500,'end':530}]\n"
                "j=b.pick_jobs(pk,2,9000,{'y'})\nassert [x['tag'] for x in j]==['px-c0-L2','px-c1-L2'],j\n"
                "assert {x['cam_rect'] for x in j}=={b.CAM_LAYOUTS['A'],b.CAM_LAYOUTS['B']}")
        r = run(code, BATCH_SRC="2932652958", BATCH_LEN="10000", BATCH_PICKS="1")
        self.assertEqual(r.returncode, 0, r.stderr)
    def test_first_stream_unchanged_without_picks(self):
        r = run("from clip_engine import batch as b\nassert not b.PICKS and b.PASS_FILE.endswith('batch_pass.json')")
        self.assertEqual(r.returncode, 0, r.stderr)

if __name__ == "__main__":
    unittest.main()
