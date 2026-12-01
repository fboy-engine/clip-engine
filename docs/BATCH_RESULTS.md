# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/46701805364

**PASS 0 / FAIL 16 / SKIP 0 / CRASH 0 / TIMEOUT 1** out of 17

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 9
- cam benchmark: 3
- captions: 3
- panel check: 1
- timeout: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| s0-r1g1 | stream 0-70.6 s | 0-70.6 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1406, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at; rectangle aspect 0.48 is not a cam shape): pass cam_rect |  | clip-46701805364-s0-r1g1 |
| s0-r1g2 | stream 28-99.3 s | 28-99.3 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [1406, 0, 1920, 1080] (3 of 4 sides have no border and no frame edge to stop at; rectangle aspect 0.48 is not a cam shape): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1406, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at; rectangle aspect 0.48 is not a cam shape): pass cam_rect |  | clip-46701805364-s0-r1g2 |
| s0-r1g3 | stream 71-142 s | 71-142 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1407, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at; rectangle aspect 0.47 is not a cam shape): pass cam_rect |  | clip-46701805364-s0-r1g3 |
| s0-r1g4 | stream 240-300 s | 240-300 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 60.0s): skip this moment |  | clip-46701805364-s0-r1g4 |
| s0-r1g5 | stream 333-387.9 s | 333-387.9 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 74% of the speech seconds (need 80%); captions cover only 17% of the whole clip window with no exclusions (need 50%) |  | clip-46701805364-s0-r1g5 |
| s0-r1g6 | stream 472-549 s | 472-549 dense | FAIL | FAIL render: ValueError: dense cut: no start in 504.183-549s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 15, 'mid_word': 14, 'shown_strip_frozen': 0, 'silent': 1, 'no_speech': 0, 'valid': 0}) |  | clip-46701805364-s0-r1g6 |
| s1800-r1g1 | stream 1885-1952 s | 85-152 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 39% of the whole clip window with no exclusions (need 50%) |  | clip-46701805364-s1800-r1g1 |
| s2100-r1g1 | stream 2491-2567 s | 391-467 dense | FAIL | FAIL render: ValueError: dense cut: no start in 391-467s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 125, 'mid_word': 83, 'shown_strip_frozen': 10, 'silent': 32, 'no_speech': 0, 'valid': 0}) |  | clip-46701805364-s2100-r1g1 |
| s2100-r1g2 | stream 2599-2653.7 s | 499-553.7 dense | FAIL | FAIL render: ValueError: dense cut: no start in 499-553.7s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 13, 'mid_word': 11, 'shown_strip_frozen': 1, 'silent': 1, 'no_speech': 0, 'valid': 0}) |  | clip-46701805364-s2100-r1g2 |
| s2400-r1g1 | stream 2686-2748 s | 286-348 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 45% of the speech seconds (need 80%); 1 unresolved disagreement(s): ocr has ['give', 'me'] but the speech gap is 0.05 s; captions cover only 28% of the whole clip window with no exclusions (need 50%) |  | clip-46701805364-s2400-r1g1 |
| s3000-r1g1 | stream 3157-3218 s | 157-218 dense | FAIL | FAIL render: ValueError: panel check failed (the grade's own measurement, so this clip would fail the grade): 56.9% inside on 100.0% detected frames of 58 (needs >= 90%); cut at 12.5s, 13s, 13.5s, 14s, 14.5s, 15.5s, 16s, 16.5s, 17s, 17.5s, 19s, 19.5s (out/tracking.json has the numbers; the render-time tracker said 96.8%) |  | clip-46701805364-s3000-r1g1 |
| s3000-r1g2 | stream 3257-3332 s | 257-332 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 2 valid starts (window ends 75.0s): skip this moment |  | clip-46701805364-s3000-r1g2 |
| s3000-r1g3 | stream 3367-3436.2 s | 367-436.2 dense | FAIL | FAIL render: ValueError: dense cut: no start in 367-436.2s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 32, 'mid_word': 26, 'shown_strip_frozen': 5, 'silent': 1, 'no_speech': 0, 'valid': 0}) |  | clip-46701805364-s3000-r1g3 |
| s3000-r1g4 | stream 3408-3477 s | 408-477 dense | FAIL | FAIL render: ValueError: dense cut: no start in 408-477s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 18, 'mid_word': 12, 'shown_strip_frozen': 1, 'silent': 4, 'no_speech': 1, 'valid': 0}) |  | clip-46701805364-s3000-r1g4 |
| s600-r1g1 | stream 907-962 s | 307-362 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 3 valid starts (window ends 55.0s): skip this moment |  | clip-46701805364-s600-r1g1 |
| s600-r1g2 | stream 997-1093 s | 397-493 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 5 valid starts (window ends 96.0s): skip this moment |  | clip-46701805364-s600-r1g2 |
| s1200-r1g1 | stream 1364-1418.1 s | 164-218.1 dense | TIMEOUT | The job has exceeded the maximum execution time of 50m0s |  |  |
