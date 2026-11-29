# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/46288144056

**PASS 2 / FAIL 21 / SKIP 0 / CRASH 0 / TIMEOUT 1** out of 24

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 11
- captions: 6
- cam benchmark: 2
- cam quality: 1
- timeout: 1
- tracking: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| s0-r1w3-L3 | stream 190-254.9 s | 190-254.9 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46288144056-s0-r1w3-L3 |
| s1200-r1w2-L3 | stream 1572-1636 s | 372-436 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46288144056-s1200-r1w2-L3 |
| s0-r1w7-L3 | stream 467-532.5 s | 467-532.5 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 39% of the whole clip window with no exclusions (need 50%) |  | clip-46288144056-s0-r1w7-L3 |
| s1200-r1w1-L3 | stream 1635-1698 s | 435-498 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46288144056-s1200-r1w1-L3 |
| s1200-r1w6-L3 | stream 1258-1321.2 s | 58-121.2 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 63.2s): skip this moment |  | clip-46288144056-s1200-r1w6-L3 |
| s1200-r1w7-L3 | stream 1316-1380.2 s | 116-180.2 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 78% of the speech seconds (need 80%); captions cover only 13% of the whole clip window with no exclusions (need 50%) |  | clip-46288144056-s1200-r1w7-L3 |
| s1200-r1w8-L3 | stream 1673-1740.6 s | 473-540.6 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [1346, 0, 1920, 1080] (3 of 4 sides have no border and no frame edge to stop at): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1348, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46288144056-s1200-r1w8-L3 |
| s1800-r1w13-L3 | stream 1800-1861.3 s | 0-61.3 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 37% of the whole clip window with no exclusions (need 50%) |  | clip-46288144056-s1800-r1w13-L3 |
| s1800-r1w2-L3 | stream 2320-2383 s | 520-583 dense | FAIL | FAIL render: ValueError: dense cut: no start in 520-583s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 12, 'mid_word': 8, 'shown_strip_frozen': 4, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46288144056-s1800-r1w2-L3 |
| s1800-r1w4-L3 | stream 1837-1899.7 s | 37-99.7 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 50% of the whole clip window with no exclusions (need 50%) |  | clip-46288144056-s1800-r1w4-L3 |
| s1800-r1w6-L3 | stream 2001-2063.5 s | 201-263.5 dense | FAIL | FAIL render: ValueError: dense cut: no start in 201-263.5s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 41, 'mid_word': 32, 'shown_strip_frozen': 9, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46288144056-s1800-r1w6-L3 |
| s2100-r1w3-L3 | stream 2489-2551.5 s | 389-451.5 dense | FAIL | FAIL render: ValueError: dense cut: no start in 389-451.5s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 78, 'mid_word': 51, 'shown_strip_frozen': 8, 'silent': 19, 'no_speech': 0, 'valid': 0}) |  | clip-46288144056-s2100-r1w3-L3 |
| s2100-r1w6-L3 | stream 2639-2700 s | 539-600 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46288144056-s2100-r1w6-L3 |
| s2400-r1w12-L3 | stream 2935-3000 s | 535-600 dense | FAIL | FAIL render: ValueError: cam quality gate failed in the benchmark: blockiness 1.0078 is not lower than plain lanczos 1.0078 |  | clip-46288144056-s2400-r1w12-L3 |
| s2400-r1w5-L3 | stream 2789-2855 s | 389-455 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): 3 unresolved disagreement(s): ocr has ["he's", 'too', 'fucking', 'good', 'everything'] but the speech gap is 0.31 s; ocr has ['know'] but the speech gap is 0.10 s; ocr has ['can'] but the speech gap is 0.06 s |  | clip-46288144056-s2400-r1w5-L3 |
| s3000-r1w1-L3 | stream 3318-3381.5 s | 318-381.5 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46288144056-s3000-r1w1-L3 |
| s3000-r1w6-L3 | stream 3068-3132 s | 68-132 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): 1 unresolved disagreement(s): ocr has ['anyone', 'who'] but the speech gap is 0.07 s |  | clip-46288144056-s3000-r1w6-L3 |
| s3000-r1w9-L3 | stream 3364-3427 s | 364-427 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 63.0s): skip this moment |  | clip-46288144056-s3000-r1w9-L3 |
| s3172-r1w10-L3 | stream 3666-3729.5 s | 494-557.5 dense | FAIL | FAIL render: ValueError: dense cut: no start in 494-557.5s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 8, 'mid_word': 4, 'shown_strip_frozen': 4, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46288144056-s3172-r1w10-L3 |
| s600-r1w10-L3 | stream 1038-1103 s | 438-503 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 8 valid starts (window ends 65.0s): skip this moment |  | clip-46288144056-s600-r1w10-L3 |
| s600-r1w2-L3 | stream 1079-1142 s | 479-542 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46288144056-s600-r1w2-L3 |
| s600-r1w3-L3 | stream 695-757 s | 95-157 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 7 valid starts (window ends 62.0s): skip this moment |  | clip-46288144056-s600-r1w3-L3 |
| s600-r1w8-L3 | stream 1117-1184.4 s | 517-584.4 dense | FAIL | FAIL render: ValueError: tracking gate failed: subject inside the panel in 34.0% of sampled frames (needs >= 78%); sources {'person': 16.4, 'vehicle': 7.3, 'motion': 36.4, 'none': 40.0}; cut at [4.5, 5.0, 11.0, 15.0, 15.5, 17.0, 17.5, 20.5, 22.0, 22.5, 23.0, 23.5] (out/tracking.json has every sample) |  | clip-46288144056-s600-r1w8-L3 |
| s600-r1w9-L3 | stream 750-813 s | 150-213 dense | TIMEOUT | FAIL render: stage captions_check timed out after 10 min (budget for this stage) |  | clip-46288144056-s600-r1w9-L3 |
