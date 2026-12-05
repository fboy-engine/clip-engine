# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/47560357568

**PASS 0 / FAIL 6 / SKIP 0 / CRASH 0 / TIMEOUT 0** out of 6

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 3
- cam enhance: 1
- no facecam: 1
- panel check: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| pbeach-c0-L4 | stream 1196-1276 s | 0-80 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-80s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 0, 'mid_word': 0, 'shown_strip_frozen': 0, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47560357568-pbeach-c0-L4 |
| pcar-c0-L4 | stream 907-987 s | 0-80 dense | FAIL | FAIL render: ValueError: cam enhance: super-resolution takes 2.78 s per frame, too slow for a 25.6 s clip even at 8 fps (budget 720 s): refusing the clip, plain lanczos is not shipped |  | clip-47560357568-pcar-c0-L4 |
| pglasses-c0-L4 | stream 754-834 s | 0-80 dense | FAIL | FAIL render: ValueError: panel check failed (the grade's own measurement, so this clip would fail the grade): 67.9% inside on 91.4% detected frames of 58 (needs >= 70%); cut at 1.5s, 2.5s, 3s, 4.5s, 5s, 5.5s, 6s, 6.5s, 7s, 7.5s, 8s, 9.5s (out/tracking.json has the numbers; the render-time tracker said 82.6%) |  | clip-47560357568-pglasses-c0-L4 |
| pgun-c0-L4 | stream 4328-4408 s | 0-80 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-80s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 101, 'mid_word': 81, 'shown_strip_frozen': 20, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47560357568-pgun-c0-L4 |
| pjl-c0-L4 | stream 8521-8582 s | 0-61 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-61s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 31, 'mid_word': 26, 'shown_strip_frozen': 0, 'silent': 5, 'no_speech': 0, 'valid': 0}) |  | clip-47560357568-pjl-c0-L4 |
| pwall-c0-L4 | stream 9065-9145 s | 0-80 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47560357568-pwall-c0-L4 |
