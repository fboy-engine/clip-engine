# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/46414274548

**PASS 0 / FAIL 7 / SKIP 0 / CRASH 8 / TIMEOUT 1** out of 16

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- crash: 8
- cut planner: 4
- cam benchmark: 1
- captions: 1
- timeout: 1
- tracking: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| s1200-r1w1-L1 | stream 1635-1698 s | 435-498 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46414274548-s1200-r1w1-L1 |
| s1200-r1w6-L1 | stream 1258-1321.2 s | 58-121.2 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 63.2s): skip this moment |  | clip-46414274548-s1200-r1w6-L1 |
| s1200-r1w9-L1 | stream 1316-1380.2 s | 116-180.2 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 78% of the speech seconds (need 80%); captions cover only 13% of the whole clip window with no exclusions (need 50%) |  | clip-46414274548-s1200-r1w9-L1 |
| s1800-r1w2-L1 | stream 2320-2383 s | 520-583 dense | FAIL | FAIL render: ValueError: dense cut: no start in 520-583s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 12, 'mid_word': 8, 'shown_strip_frozen': 4, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46414274548-s1800-r1w2-L1 |
| s1800-r1w6-L1 | stream 2001-2063.5 s | 201-263.5 dense | FAIL | FAIL render: ValueError: dense cut: no start in 201-263.5s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 41, 'mid_word': 32, 'shown_strip_frozen': 9, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46414274548-s1800-r1w6-L1 |
| s600-r1w11-L1 | stream 1137-1200 s | 537-600 dense | FAIL | FAIL render: ValueError: tracking gate failed: subject inside the panel in 33.3% of sampled frames (needs >= 78%); sources {'person': 5.9, 'vehicle': 0.0, 'motion': 76.5, 'none': 17.6}; cut at [1.5, 2.0, 3.0, 3.5, 6.5, 7.0, 7.5, 8.0, 8.5, 9.5, 10.0, 10.5] (out/tracking.json has every sample) |  | clip-46414274548-s600-r1w11-L1 |
| s600-r1w4-L1 | stream 695-757 s | 95-157 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 7 valid starts (window ends 62.0s): skip this moment |  | clip-46414274548-s600-r1w4-L1 |
| s1800-r1w4-L1 | stream 1837-1899.7 s | 37-99.7 dense | CRASH | The run was canceled by @fboy-engine. \| The operation was canceled. |  | clip-46414274548-s1800-r1w4-L1 |
| s2100-r1w6-L1 | stream 2639-2700 s | 539-600 dense | CRASH | The run was canceled by @fboy-engine. \| The operation was canceled. |  | clip-46414274548-s2100-r1w6-L1 |
| s2400-r1w12-L1 | stream 2935-3000 s | 535-600 dense | CRASH | The run was canceled by @fboy-engine. \| The operation was canceled. |  |  |
| s2400-r1w5-L1 | stream 2789-2855 s | 389-455 dense | CRASH | The run was canceled by @fboy-engine. \| The operation was canceled. |  | clip-46414274548-s2400-r1w5-L1 |
| s3000-r1w10-L1 | stream 3031-3096.4 s | 31-96.4 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s3000-r1w2-L1 | stream 3342-3405 s | 342-405 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s3172-r1w10-L1 | stream 3666-3729.5 s | 494-557.5 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s600-r1w2-L1 | stream 1079-1142 s | 479-542 dense | CRASH | The run was canceled by @fboy-engine. \| The operation was canceled. |  | clip-46414274548-s600-r1w2-L1 |
| s600-r1w8-L1 | stream 750-813 s | 150-213 dense | TIMEOUT | FAIL render: stage captions_check timed out after 10 min (budget for this stage) |  | clip-46414274548-s600-r1w8-L1 |
