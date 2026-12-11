import unittest

from oxillery import edit, post

CFG = {"accounts": {"oxillery.clip": "ca_a", "oxillery.cilp": "ca_b"}, "gap_hours": 2, "max_per_day": 3,
       "sheet_id": "s", "tab": "Oxillery"}
NOW = 1_800_000_000
HEAD = ["clip", "account", "state", "link", "approved_utc", "posted_utc", "note"]


def rows(*items):
    return post.rows_of([HEAD] + [list(i) for i in items])


def approved(clip="ox-a.mp4", account="oxillery.clip", age=60):
    return [clip, account, "APPROVED", "", post.stamp(NOW - age)]


def posted(clip, account, ago):
    return [clip, account, "POSTED", "l", "", post.stamp(NOW - ago)]


class Rules(unittest.TestCase):
    def act(self, *items):
        return post.decide(rows(*items), CFG, NOW)[0]

    def test_nothing_without_approval(self):
        self.assertEqual(self.act(), "idle")
        self.assertEqual(self.act(posted("ox-a.mp4", "oxillery.clip", 99999)), "idle")

    def test_clip_never_goes_to_a_second_account(self):
        self.assertEqual(self.act(posted("ox-a.mp4", "oxillery.cilp", 99999), approved()), "refuse")

    def test_timer_cap_and_account(self):
        self.assertEqual(self.act(approved()), "post")
        self.assertEqual(self.act(posted("ox-b.mp4", "oxillery.clip", 3600), approved()), "refuse")
        three = [posted("ox-%d.mp4" % i, "oxillery.clip", 10000 + i * 9000) for i in range(3)]
        self.assertEqual(self.act(*three, approved()), "refuse")
        self.assertEqual(self.act(approved(account="lauren.clipx")), "refuse")
        self.assertEqual(self.act(approved(age=7200)), "refuse")

    def test_any_error_stops_everything(self):
        for state in post.STOP:
            self.assertEqual(self.act(["ox-z.mp4", "oxillery.cilp", state], approved()), "halt")


class Fake:
    def __init__(self, fail=None, username="oxillery.clip"):
        self.calls, self.fail, self.username = [], fail, username

    def execute(self, slug, args):
        self.calls.append(slug)
        if slug == self.fail:
            raise RuntimeError("boom")
        if "USER_INFO" in slug:
            return {"id": "1", "username": self.username}
        return {"id": "9", "permalink": "https://www.instagram.com/reel/X/"}


class Publish(unittest.TestCase):
    def go(self, f):
        return post.publish(f, "oxillery.clip", "u", "c", sleep=lambda s: None)[0]

    def test_outcomes_and_no_retry(self):
        self.assertEqual(self.go(Fake()), "POSTED")
        wrong = Fake(username="lauren.clipx")
        self.assertEqual(self.go(wrong), "FAILED")
        self.assertEqual(len(wrong.calls), 1)
        f = Fake(fail="INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH")
        self.assertEqual(self.go(f), "UNCERTAIN")
        self.assertEqual(f.calls.count("INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH"), 1)
        self.assertEqual(self.go(Fake(fail=post.COMMENT)), "POSTED_ERROR")


class Edit(unittest.TestCase):
    def test_crop_stops_under_the_chin_and_text_clears_the_picture(self):
        x, y, w, h = edit.crop_box(720, 1280, (0, 1), (0.35, 0.28, 0.3, 0.2))
        self.assertLessEqual(y + h, 1280 * (0.28 + 0.2 * 1.55) + 1)
        self.assertLessEqual(y, 1280 * 0.28)
        px, py, pw, ph = edit.pic_box(w, h)
        self.assertTrue(edit.HOOK_Y + 100 <= py and py + ph < edit.CAP_Y - 60)   # picture band starts at PIC_TOP (270)

    def test_caption_text(self):
        c = edit.post_caption("my dog did it")
        for part in ("@oxillery", "follow @oxillery for more", "#oxillery #streamer"):
            self.assertIn(part, c)
        with self.assertRaises(ValueError):
            edit.post_caption("my onlyfans")


class DuplicateAndGraphTests(unittest.TestCase):
    USED = {"A": "what pokemon are mexican well the first one is hawlucha and then ludicolo for sure and more"}

    def test_same_words_other_code_is_a_duplicate(self):
        self.assertEqual(edit.duplicate_of("What Pokemon are Mexican? Well, the first one is Hawlucha and then Ludicolo for sure", self.USED), "A")

    def test_different_clip_is_not(self):
        self.assertIsNone(edit.duplicate_of("my dad bought a car and we drove all night long to the beach house", self.USED))

    def test_graph_zooms_per_frame_and_denoises(self):
        g = edit.video_graph((0, 190, 720, 790), (0.5, 0.4), 20, 12, "x.ass", "f")
        self.assertIn("eval=frame", g)
        self.assertIn("hqdn3d", g)
        self.assertNotIn("zoompan", g)
        self.assertIn("-crf", edit.ENC)


if __name__ == "__main__":
    unittest.main()
