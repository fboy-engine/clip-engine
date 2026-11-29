import unittest
from clip_engine import camfind, subject, panel_check


class Block(unittest.TestCase):
    def test_block_extends_to_the_outer_edge(self):
        w, h = 1920, 1080
        rect = (1562.0, 0.0, 1920.0, 420.0)
        vl = [{"x": 1304.0, "y0": 0.0, "y1": 425.0}, {"x": 1562.0, "y0": 0.0, "y1": 420.0}]
        hl = [{"y": 424.0, "x0": 1304.0, "x1": 1920.0}]
        self.assertEqual(camfind.extend_block(rect, vl, hl, w, h)[0], 1304.0)

    def test_real_evidence_border_starts_inside_the_block(self):
        # run 46232897463, a clip whose block edge sits at x 1304 while the bottom border only starts at x 1386
        rect = (1563.5, 0.0, 1920.0, 422.5)
        vl = [{"x": 866.0, "y0": 466.0, "y1": 588.0}, {"x": 1304.0, "y0": 0.0, "y1": 370.0}, {"x": 1456.0, "y0": 331.0, "y1": 426.0}]
        hl = [{"y": 415.0, "x0": 1619.0, "x1": 1920.0}, {"y": 422.0, "x0": 1386.0, "x1": 1920.0}]
        self.assertEqual(camfind.extend_block(rect, vl, hl, 1920, 1080)[0], 1304.0)

    def test_cam_picture_that_stops_short_of_the_frame_edge(self):
        # another clip: three borders all end near x 1886 while the rect runs to 1920
        rect = (1346.0, 0.0, 1920.0, 436.0)
        hl = [{"y": 400.0, "x0": 1704.0, "x1": 1885.0}, {"y": 419.0, "x0": 1424.0, "x1": 1886.0}, {"y": 436.0, "x0": 1347.0, "x1": 1887.0}]
        self.assertEqual(camfind.trim_cam_end(rect, hl, 1920, 1080)[2], 1887.0)
        self.assertEqual(camfind.trim_cam_end(rect, hl[:1], 1920, 1080), rect)

    def test_no_closing_vertical_edge_means_no_change(self):
        rect = (1562.0, 0.0, 1920.0, 420.0)
        hl = [{"y": 424.0, "x0": 1304.0, "x1": 1920.0}]
        self.assertEqual(camfind.extend_block(rect, [], hl, 1920, 1080), rect)


class Boundary(unittest.TestCase):
    def test_overflow_toward_the_blocked_side_is_not_a_miss(self):
        box = (0.50, 0.1, 0.70, 0.9)
        st = subject.inside_stats([box], [0.0], [100.0], [845.0], 1920, bounds=(0.0, 100.0))
        self.assertEqual(st["in_panel_pct"], 100.0)
        st = subject.inside_stats([box], [0.0], [100.0], [845.0], 1920, bounds=(0.0, 400.0))
        self.assertEqual(st["in_panel_pct"], 0.0)

    def test_panel_check_boundary(self):
        dets = [[(10.0, 5.0, 540.0, 100.0, 0.9)]]
        frames = [None]
        m = panel_check.measure(frames, [(100.0, 0, 845, 1080)], [0.0], detect=lambda im, w: dets[0], prep=lambda f, b: None, bounds=(0.0, 100.0))
        self.assertEqual(m["inside_pct"], 100.0)
        m = panel_check.measure(frames, [(100.0, 0, 845, 1080)], [0.0], detect=lambda im, w: dets[0], prep=lambda f, b: None)
        self.assertEqual(m["inside_pct"], 0.0)


if __name__ == "__main__":
    unittest.main()
