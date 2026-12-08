"""docs/apps_script/lauren2: the Lauren folder rename and the Oxillery Drive folder.

The real Code.gs and Ox.gs run under node with a fake of the Apps Script services (tests/apps_script_mock.js);
the node test files tests/apps_script_lauren2_test.js and tests/apps_script_ox_test.js hold the checks.
Static checks here keep the two sides, the engine and the workflows pointed at the same names.
"""
import glob
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "docs", "apps_script", "lauren2")


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


CODE = read("docs", "apps_script", "lauren2", "Code.gs")


class LaurenFolderNames(unittest.TestCase):
    def test_pool_name_and_old_names(self):
        self.assertIn("var POOL_NAME = 'Lauren';", CODE)
        old = re.search(r"var POOL_OLD = \[(.*?)\];", CODE).group(1)
        self.assertEqual(re.findall(r"'([^']*)'", old), ["Lauren Hamden", "ClipPool"])

    def test_rename_is_in_place_and_never_a_copy(self):
        body = CODE[CODE.index("function pool_()"):CODE.index("function props_()")]
        self.assertIn(".setName(POOL_NAME)", body)
        self.assertNotIn("makeCopy", CODE)
        self.assertNotIn("moveTo", CODE)


class NodeTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_node_tests(self):
        files = sorted(glob.glob(os.path.join(ROOT, "tests", "apps_script_*_test.js")))
        mine = [f for f in files if "lauren2" in f or "_ox_" in f]
        self.assertTrue(mine)
        for f in mine:
            p = subprocess.run(["node", "--test", f], capture_output=True, text=True, timeout=120)
            self.assertEqual(p.returncode, 0, f + "\n" + p.stdout[-3000:] + p.stderr[-2000:])


if __name__ == "__main__":
    unittest.main()
