# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/46387904986

**PASS 2 / FAIL 20 / SKIP 0 / CRASH 0 / TIMEOUT 1** out of 23

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 10
- captions: 7
- cam benchmark: 2
- cam quality: 1
- timeout: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| s1200-w4 | stream 1527-1590.5 s | 327-390.5 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46387904986-s1200-w4 |
| s600-w2 | stream 629-691.9 s | 29-91.9 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46387904986-s600-w2 |
| s0-w1 | stream 371-433 s | 371-433 dense | FAIL | FAIL render: ValueError: cam quality gate failed (the enhanced cam block does not beat plain lanczos): face fidelity 0.9528 is below 0.96 (the enhanced block drifts from the real face) |  | clip-46387904986-s0-w1 |
| s0-w3 | stream 286-350.8 s | 286-350.8 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 69% of the speech seconds (need 80%); captions cover only 48% of the whole clip window with no exclusions (need 50%) |  | clip-46387904986-s0-w3 |
| s0-w5 | stream 535-600 s | 535-600 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 4 valid starts (window ends 65.0s): skip this moment |  | clip-46387904986-s0-w5 |
| s1200-w1 | stream 1200-1261.1 s | 0-61.1 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46387904986-s1200-w1 |
| s1200-w2 | stream 1402-1467.6 s | 202-267.6 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no border and no frame edge to stop at): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46387904986-s1200-w2 |
| s1200-w3 | stream 1472-1537 s | 272-337 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 43% of the whole clip window with no exclusions (need 50%) |  | clip-46387904986-s1200-w3 |
| s1800-w1 | stream 2121-2182.5 s | 321-382.5 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 61.5s): skip this moment |  | clip-46387904986-s1800-w1 |
| s1800-w2 | stream 1938-1999.9 s | 138-199.9 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 42% of the whole clip window with no exclusions (need 50%) |  | clip-46387904986-s1800-w2 |
| s1800-w4 | stream 2054-2114.9 s | 254-314.9 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 27% of the whole clip window with no exclusions (need 50%) |  | clip-46387904986-s1800-w4 |
| s2100-w3 | stream 2443-2505.5 s | 343-405.5 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46387904986-s2100-w3 |
| s2100-w5 | stream 2372-2432.3 s | 272-332.3 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 3 valid starts (window ends 60.3s): skip this moment |  | clip-46387904986-s2100-w5 |
| s2400-w2 | stream 2734-2797 s | 334-397 dense | FAIL | FAIL render: ValueError: dense cut: no start in 334-397s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 16, 'mid_word': 13, 'shown_strip_frozen': 0, 'silent': 3, 'no_speech': 0, 'valid': 0}) |  | clip-46387904986-s2400-w2 |
| s2400-w3 | stream 2856-2920.5 s | 456-520.5 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46387904986-s2400-w3 |
| s3000-w1 | stream 3204-3271.5 s | 204-271.5 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 2 valid starts (window ends 67.5s): skip this moment |  | clip-46387904986-s3000-w1 |
| s3000-w2 | stream 3463-3525.5 s | 463-525.5 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46387904986-s3000-w2 |
| s3000-w4 | stream 3109-3171.7 s | 109-171.7 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 47% of the whole clip window with no exclusions (need 50%) |  | clip-46387904986-s3000-w4 |
| s3000-w5 | stream 3537-3598 s | 537-598 dense | FAIL | FAIL render: ValueError: dense cut: no start in 537-598s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 17, 'mid_word': 9, 'shown_strip_frozen': 8, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46387904986-s3000-w5 |
| s3172-w4 | stream 3609-3675 s | 437-503 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 5 valid starts (window ends 66.0s): skip this moment |  | clip-46387904986-s3172-w4 |
| s600-w1 | stream 948-1011.5 s | 348-411.5 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 42% of the whole clip window with no exclusions (need 50%) |  | clip-46387904986-s600-w1 |
| s600-w4 | stream 855-921 s | 255-321 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 12% of the whole clip window with no exclusions (need 50%) |  | clip-46387904986-s600-w4 |
| s2100-w2 | stream 2553-2614.5 s | 453-514.5 dense | TIMEOUT | FAIL render: stage captions_check timed out after 10 min (budget for this stage) |  | clip-46387904986-s2100-w2 |
