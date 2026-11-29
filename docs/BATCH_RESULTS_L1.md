# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/46282793014

**PASS 4 / FAIL 19 / SKIP 1 / CRASH 31 / TIMEOUT 0** out of 55

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- crash: 31
- captions: 9
- cut planner: 5
- cam benchmark: 3
- cam enhance: 2
- find: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| s0-w1-L1 | stream 371-433 s | 371-433 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46282793014-s0-w1-L1 |
| s0-w4-L1 | stream 264-327 s | 264-327 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46282793014-s0-w4-L1 |
| s1200-w5-L1 | stream 1527-1590.5 s | 327-390.5 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46282793014-s1200-w5-L1 |
| s600-w2-L1 | stream 629-691.9 s | 29-91.9 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46282793014-s600-w2-L1 |
| s0-w2-L1 | stream 398-461 s | 398-461 dense | FAIL | FAIL render: ValueError: cam enhance: super-resolution takes 2.58 s per frame, too slow for a 29.9 s clip even at 8 fps (budget 720 s): refusing the clip, plain lanczos is not shipped |  | clip-46282793014-s0-w2-L1 |
| s0-w3-L1 | stream 286-350.8 s | 286-350.8 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 69% of the speech seconds (need 80%); captions cover only 48% of the whole clip window with no exclusions (need 50%) |  | clip-46282793014-s0-w3-L1 |
| s0-w5-L1 | stream 535-600 s | 535-600 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 4 valid starts (window ends 65.0s): skip this moment |  | clip-46282793014-s0-w5-L1 |
| s1200-w1-L1 | stream 1200-1261.1 s | 0-61.1 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46282793014-s1200-w1-L1 |
| s1200-w2-L1 | stream 1402-1467.6 s | 202-267.6 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no border and no frame edge to stop at): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46282793014-s1200-w2-L1 |
| s1200-w3-L1 | stream 1472-1537 s | 272-337 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 43% of the whole clip window with no exclusions (need 50%) |  | clip-46282793014-s1200-w3-L1 |
| s1200-w4-L1 | stream 1427-1493.3 s | 227-293.3 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 38% of the whole clip window with no exclusions (need 50%) |  | clip-46282793014-s1200-w4-L1 |
| s1800-w1-L1 | stream 2121-2182.5 s | 321-382.5 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 61.5s): skip this moment |  | clip-46282793014-s1800-w1-L1 |
| s1800-w2-L1 | stream 1938-1999.9 s | 138-199.9 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 42% of the whole clip window with no exclusions (need 50%) |  | clip-46282793014-s1800-w2-L1 |
| s1800-w3-L1 | stream 2074-2139.5 s | 274-339.5 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 38% of the whole clip window with no exclusions (need 50%) |  | clip-46282793014-s1800-w3-L1 |
| s1800-w4-L1 | stream 2054-2114.9 s | 254-314.9 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 27% of the whole clip window with no exclusions (need 50%) |  | clip-46282793014-s1800-w4-L1 |
| s1800-w5-L1 | stream 2158-2221 s | 358-421 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1346, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46282793014-s1800-w5-L1 |
| s2100-w2-L1 | stream 2443-2505.5 s | 343-405.5 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46282793014-s2100-w2-L1 |
| s2100-w4-L1 | stream 2404-2471.5 s | 304-371.5 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 2 valid starts (window ends 67.5s): skip this moment |  | clip-46282793014-s2100-w4-L1 |
| s2100-w5-L1 | stream 2372-2432.3 s | 272-332.3 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 3 valid starts (window ends 60.3s): skip this moment |  | clip-46282793014-s2100-w5-L1 |
| s600-w1-L1 | stream 948-1011.5 s | 348-411.5 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 42% of the whole clip window with no exclusions (need 50%) |  | clip-46282793014-s600-w1-L1 |
| s600-w3-L1 | stream 652-710 s | 52-110 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 41% of the whole clip window with no exclusions (need 50%) |  | clip-46282793014-s600-w3-L1 |
| s600-w4-L1 | stream 600-665.1 s | 0-65.1 dense | FAIL | FAIL render: ValueError: cam enhance: in-between frames show double edges with both the optical-flow and the nearest-frame mode (flow: keyframe fidelity 0.9359, in-between mean 0.9096 (min 0.7830); allowed drop 0.03 mean, 0.08 worst; nearest: keyframe fidelity 0.9359, in-between mean 0.9369 (min 0.8110); allowed drop 0.03 mean, 0.08 worst): refusing the clip |  | clip-46282793014-s600-w4-L1 |
| s600-w5-L1 | stream 855-921 s | 255-321 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 12% of the whole clip window with no exclusions (need 50%) |  | clip-46282793014-s600-w5-L1 |
| c8 | clip #8 | - | SKIP | find gave no candidate window |  |  |
| c1-dense-L1 | clip #1 | 0-37.6 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c1-plain-L1 | clip #1 | 0-37.6 | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c3-dense-L1 | clip #3 | 0-60 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c3-plain-L1 | clip #3 | 0-60 | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c4-dense-L1 | clip #4 | 0-35 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c4-plain-L1 | clip #4 | 0-35 | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c5-dense-L1 | clip #5 | 0-55.6 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c5-plain-L1 | clip #5 | 0-55.6 | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c6-dense-L1 | clip #6 | 0-30 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c6-plain-L1 | clip #6 | 0-30 | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c7-dense-L1 | clip #7 | 0-60 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c7-plain-L1 | clip #7 | 0-60 | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c9-dense-L1 | clip #9 | 0-45 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| c9-plain-L1 | clip #9 | 0-45 | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s2100-w1-L1 | stream 2121-2183 s | 21-83 dense | CRASH | The run was canceled by @fboy-engine. \| The operation was canceled. |  | clip-46282793014-s2100-w1-L1 |
| s2100-w3-L1 | stream 2553-2614.5 s | 453-514.5 dense | CRASH | The run was canceled by @fboy-engine. \| The operation was canceled. |  | clip-46282793014-s2100-w3-L1 |
| s2400-w1-L1 | stream 2734-2797 s | 334-397 dense | CRASH | The run was canceled by @fboy-engine. \| The operation was canceled. |  | clip-46282793014-s2400-w1-L1 |
| s2400-w2-L1 | stream 2856-2920.5 s | 456-520.5 dense | CRASH | The run was canceled by @fboy-engine. \| The operation was canceled. |  |  |
| s2400-w3-L1 | stream 2550-2614.5 s | 150-214.5 dense | CRASH | The run was canceled by @fboy-engine. \| The operation was canceled. |  |  |
| s2400-w4-L1 | stream 2404-2470 s | 4-70 dense | CRASH | The run was canceled by @fboy-engine. \| The operation was canceled. |  |  |
| s2400-w5-L1 | stream 2445-2506 s | 45-106 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s3000-w1-L1 | stream 3204-3271.5 s | 204-271.5 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s3000-w2-L1 | stream 3463-3525.5 s | 463-525.5 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s3000-w3-L1 | stream 3497-3557.5 s | 497-557.5 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s3000-w4-L1 | stream 3109-3171.7 s | 109-171.7 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s3000-w5-L1 | stream 3537-3598 s | 537-598 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s3172-w1-L1 | stream 3204-3270 s | 32-98 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s3172-w2-L1 | stream 3468-3528.5 s | 296-356.5 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s3172-w3-L1 | stream 3497-3557.5 s | 325-385.5 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s3172-w4-L1 | stream 3609-3675 s | 437-503 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
| s3172-w5-L1 | stream 3543-3606.6 s | 371-434.6 dense | CRASH | job conclusion: unknown, no verdict in the log |  |  |
