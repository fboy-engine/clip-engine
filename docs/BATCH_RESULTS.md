# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/46171236051

**PASS 0 / FAIL 10 / SKIP 0 / CRASH 0 / TIMEOUT 0** out of 10

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 6
- captions: 2
- cam benchmark: 1
- tracking: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| s1200-r2w2 | stream 1572-1636 s | 372-436 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 54% of the whole clip window with no exclusions (need 75%) |  | clip-46171236051-s1200-r2w2 |
| s1200-r2w6 | stream 1258-1321.2 s | 58-121.2 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 63.2s): skip this moment |  | clip-46171236051-s1200-r2w6 |
| s1200-r2w7 | stream 1673-1740.6 s | 473-540.6 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [1346, 0, 1920, 1080] (3 of 4 sides have no border and no frame edge to stop at): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1348, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46171236051-s1200-r2w7 |
| s1800-r2w13 | stream 1800-1861.3 s | 0-61.3 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 89% of the speech seconds (need 90%); captions cover only 37% of the whole clip window with no exclusions (need 75%) |  | clip-46171236051-s1800-r2w13 |
| s1800-r2w6 | stream 2001-2063.5 s | 201-263.5 dense | FAIL | FAIL render: ValueError: dense cut: no start in 201-263.5s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 41, 'mid_word': 32, 'shown_strip_frozen': 9, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46171236051-s1800-r2w6 |
| s2400-r2w5 | stream 2789-2855 s | 389-455 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46171236051-s2400-r2w5 |
| s3172-r2w10 | stream 3666-3729.5 s | 494-557.5 dense | FAIL | FAIL render: ValueError: dense cut: no start in 494-557.5s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 8, 'mid_word': 4, 'shown_strip_frozen': 4, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46171236051-s3172-r2w10 |
| s600-r2w10 | stream 1038-1103 s | 438-503 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 8 valid starts (window ends 65.0s): skip this moment |  | clip-46171236051-s600-r2w10 |
| s600-r2w3 | stream 695-757 s | 95-157 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 7 valid starts (window ends 62.0s): skip this moment |  | clip-46171236051-s600-r2w3 |
| s600-r2w8 | stream 1117-1184.4 s | 517-584.4 dense | FAIL | FAIL render: ValueError: tracking gate failed: subject inside the panel in 22.6% of sampled frames (needs >= 85%); sources {'person': 16.4, 'vehicle': 7.3, 'motion': 36.4, 'none': 40.0}; cut at [4.5, 5.0, 11.0, 15.0, 15.5, 17.0, 17.5, 18.5, 19.0, 19.5, 20.0, 20.5] (out/tracking.json has every sample) |  | clip-46171236051-s600-r2w8 |
