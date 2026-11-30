# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/46417609598

**PASS 2 / FAIL 13 / SKIP 0 / CRASH 0 / TIMEOUT 0** out of 15

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 6
- cam benchmark: 3
- cam quality: 2
- captions: 2

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| s0-r1g4 | stream 128-204 s | 128-204 dense | PASS |  | GRADE: PASS (0 failed, 2 warnings, 19 passed) | clip-46417609598-s0-r1g4 |
| s600-r1g1 | stream 799-869 s | 199-269 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46417609598-s600-r1g1 |
| s0-r1g1 | stream 0-75.5 s | 0-75.5 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1406, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at; rectangle aspect 0.48 is not a cam shape): pass cam_rect |  | clip-46417609598-s0-r1g1 |
| s0-r1g2 | stream 33-109 s | 33-109 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [1406, 0, 1920, 1080] (3 of 4 sides have no border and no frame edge to stop at; rectangle aspect 0.48 is not a cam shape): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1406, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at; rectangle aspect 0.48 is not a cam shape): pass cam_rect |  | clip-46417609598-s0-r1g2 |
| s0-r1g3 | stream 81-156.5 s | 81-156.5 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1407, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at; rectangle aspect 0.47 is not a cam shape): pass cam_rect |  | clip-46417609598-s0-r1g3 |
| s0-r1g5 | stream 472-549 s | 472-549 dense | FAIL | FAIL render: ValueError: dense cut: no start in 504.183-549s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 15, 'mid_word': 14, 'shown_strip_frozen': 0, 'silent': 1, 'no_speech': 0, 'valid': 0}) |  | clip-46417609598-s0-r1g5 |
| s1200-r1g1 | stream 1576-1649 s | 376-449 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 44% of the whole clip window with no exclusions (need 50%) |  | clip-46417609598-s1200-r1g1 |
| s1200-r1g2 | stream 1684-1763 s | 484-563 dense | FAIL | FAIL render: ValueError: cam quality gate failed (the enhanced cam block does not beat plain lanczos): blockiness 1.0128 is not lower than plain lanczos 1.0089 |  | clip-46417609598-s1200-r1g2 |
| s1200-r1g3 | stream 1721-1800 s | 521-600 dense | FAIL | FAIL render: ValueError: cam quality gate failed (the enhanced cam block does not beat plain lanczos): blockiness 1.0289 is not lower than plain lanczos 1.0250 |  | clip-46417609598-s1200-r1g3 |
| s1800-r1g1 | stream 2234-2334 s | 434-534 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 37% of the whole clip window with no exclusions (need 50%) |  | clip-46417609598-s1800-r1g1 |
| s2100-r1g1 | stream 2491-2567 s | 391-467 dense | FAIL | FAIL render: ValueError: dense cut: no start in 391-467s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 125, 'mid_word': 83, 'shown_strip_frozen': 10, 'silent': 32, 'no_speech': 0, 'valid': 0}) |  | clip-46417609598-s2100-r1g1 |
| s3000-r1g1 | stream 3257-3332 s | 257-332 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 2 valid starts (window ends 75.0s): skip this moment |  | clip-46417609598-s3000-r1g1 |
| s3000-r1g2 | stream 3367-3436.2 s | 367-436.2 dense | FAIL | FAIL render: ValueError: dense cut: no start in 367-436.2s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 32, 'mid_word': 26, 'shown_strip_frozen': 5, 'silent': 1, 'no_speech': 0, 'valid': 0}) |  | clip-46417609598-s3000-r1g2 |
| s3000-r1g3 | stream 3408-3477 s | 408-477 dense | FAIL | FAIL render: ValueError: dense cut: no start in 408-477s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 18, 'mid_word': 12, 'shown_strip_frozen': 1, 'silent': 4, 'no_speech': 1, 'valid': 0}) |  | clip-46417609598-s3000-r1g3 |
| s600-r1g2 | stream 997-1093 s | 397-493 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 5 valid starts (window ends 96.0s): skip this moment |  | clip-46417609598-s600-r1g2 |
