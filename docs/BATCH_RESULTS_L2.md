# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/46295023086

**PASS 3 / FAIL 49 / SKIP 1 / CRASH 0 / TIMEOUT 2** out of 55

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 21
- captions: 14
- cam quality: 5
- cam benchmark: 3
- cam enhance: 3
- timeout: 2
- find: 1
- panel check: 1
- too short: 1
- tracking: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| s0-w4-L2 | stream 264-327 s | 264-327 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46295023086-s0-w4-L2 |
| s1200-w4-L2 | stream 1527-1590.5 s | 327-390.5 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46295023086-s1200-w4-L2 |
| s600-w2-L2 | stream 629-691.9 s | 29-91.9 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46295023086-s600-w2-L2 |
| c1-dense-L2 | clip #1 | 0-37.6 dense | FAIL | FAIL render: ValueError: cam quality gate failed in the benchmark: edge strength 15.88 is not higher than plain lanczos 16.78 |  | clip-46295023086-c1-dense-L2 |
| c1-plain-L2 | clip #1 | 0-37.6 | FAIL | FAIL render: ValueError: cam quality gate failed in the benchmark: edge strength 15.88 is not higher than plain lanczos 16.78 |  | clip-46295023086-c1-plain-L2 |
| c3-dense-L2 | clip #3 | 0-60 dense | FAIL | FAIL render: ValueError: cam quality gate failed in the benchmark: edge strength 9.23 is not higher than plain lanczos 9.23 |  | clip-46295023086-c3-dense-L2 |
| c3-plain-L2 | clip #3 | 0-60 | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 67% of the speech seconds (need 80%); captions cover only 47% of the whole clip window with no exclusions (need 50%) |  | clip-46295023086-c3-plain-L2 |
| c4-dense-L2 | clip #4 | 0-35 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 72% of the speech seconds (need 80%) |  | clip-46295023086-c4-dense-L2 |
| c5-dense-L2 | clip #5 | 0-55.6 dense | FAIL | FAIL render: ValueError: cam enhance: in-between frames show double edges with both the optical-flow and the nearest-frame mode (flow: keyframe fidelity 0.9707, in-between mean 0.9591 (min 0.8094); allowed drop 0.03 mean, 0.08 worst; nearest: keyframe fidelity 0.9707, in-between mean 0.9765 (min 0.8605); allowed drop 0.03 mean, 0.08 worst): refusing the clip |  | clip-46295023086-c5-dense-L2 |
| c5-plain-L2 | clip #5 | 0-55.6 | FAIL | FAIL render: ValueError: panel check failed (the grade's own measurement, so this clip would fail the grade): 71.4% inside on 98.6% detected frames of 71 (needs >= 90%); cut at 1.5s, 2s, 2.5s, 3s, 3.5s, 5.5s, 6s, 6.5s, 7s, 7.5s, 8s, 8.5s (out/tracking.json has the numbers; the render-time tracker said 100.0%) |  | clip-46295023086-c5-plain-L2 |
| c6-dense-L2 | clip #6 | 0-30 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-29.95s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 0, 'mid_word': 0, 'shown_strip_frozen': 0, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46295023086-c6-dense-L2 |
| c6-plain-L2 | clip #6 | 0-30 | FAIL | FAIL render: ValueError: no start in 0-29.95s where the shown strip moves and speech or a loud peak follows with 25 s left: skip this moment ({'start_s': None, 'candidates': 50, 'mid_word': 0, 'shown_strip_frozen': 0, 'silent': 50, 'no_speech_or_peak': 0}) |  | clip-46295023086-c6-plain-L2 |
| c7-dense-L2 | clip #7 | 0-60 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 8 valid starts (window ends 60.0s): skip this moment |  | clip-46295023086-c7-dense-L2 |
| c7-plain-L2 | clip #7 | 0-60 | FAIL | FAIL render: ValueError: tracking gate failed: subject inside the panel in 69.4% of sampled frames (needs >= 78%); sources {'person': 60.0, 'vehicle': 9.2, 'motion': 27.7, 'none': 3.1}; cut at [0.5, 1.0, 3.0, 4.0, 6.0, 6.5, 7.0, 8.5, 10.5, 11.5, 12.0, 12.5] (out/tracking.json has every sample) |  | clip-46295023086-c7-plain-L2 |
| c9-dense-L2 | clip #9 | 0-45 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 76% of the speech seconds (need 80%); captions cover only 33% of the whole clip window with no exclusions (need 50%) |  | clip-46295023086-c9-dense-L2 |
| c9-plain-L2 | clip #9 | 0-45 | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 31% of the whole clip window with no exclusions (need 50%) |  | clip-46295023086-c9-plain-L2 |
| s0-w1-L2 | stream 371-433 s | 371-433 dense | FAIL | FAIL render: ValueError: cam quality gate failed (the enhanced cam block does not beat plain lanczos): face fidelity 0.9596 is below 0.96 (the enhanced block drifts from the real face) |  | clip-46295023086-s0-w1-L2 |
| s0-w2-L2 | stream 398-461 s | 398-461 dense | FAIL | FAIL render: ValueError: cam enhance: super-resolution takes 2.57 s per frame, too slow for a 29.9 s clip even at 8 fps (budget 720 s): refusing the clip, plain lanczos is not shipped |  | clip-46295023086-s0-w2-L2 |
| s0-w3-L2 | stream 286-350.8 s | 286-350.8 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 69% of the speech seconds (need 80%); captions cover only 48% of the whole clip window with no exclusions (need 50%) |  | clip-46295023086-s0-w3-L2 |
| s0-w5-L2 | stream 535-600 s | 535-600 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 4 valid starts (window ends 65.0s): skip this moment |  | clip-46295023086-s0-w5-L2 |
| s1200-w1-L2 | stream 1200-1261.1 s | 0-61.1 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46295023086-s1200-w1-L2 |
| s1200-w2-L2 | stream 1402-1467.6 s | 202-267.6 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no border and no frame edge to stop at): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46295023086-s1200-w2-L2 |
| s1200-w5-L2 | stream 1427-1493.3 s | 227-293.3 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 38% of the whole clip window with no exclusions (need 50%) |  | clip-46295023086-s1200-w5-L2 |
| s1800-w1-L2 | stream 2121-2182.5 s | 321-382.5 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 61.5s): skip this moment |  | clip-46295023086-s1800-w1-L2 |
| s1800-w2-L2 | stream 1938-1999.9 s | 138-199.9 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 42% of the whole clip window with no exclusions (need 50%) |  | clip-46295023086-s1800-w2-L2 |
| s1800-w3-L2 | stream 2074-2139.5 s | 274-339.5 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 38% of the whole clip window with no exclusions (need 50%) |  | clip-46295023086-s1800-w3-L2 |
| s1800-w4-L2 | stream 2054-2114.9 s | 254-314.9 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 27% of the whole clip window with no exclusions (need 50%) |  | clip-46295023086-s1800-w4-L2 |
| s1800-w5-L2 | stream 2158-2221 s | 358-421 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1346, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46295023086-s1800-w5-L2 |
| s2100-w1-L2 | stream 2121-2183 s | 21-83 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 62.0s): skip this moment |  | clip-46295023086-s2100-w1-L2 |
| s2100-w2-L2 | stream 2553-2614.5 s | 453-514.5 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): 1 unresolved disagreement(s): ocr has ['a'] but the speech gap is 0.06 s |  | clip-46295023086-s2100-w2-L2 |
| s2100-w3-L2 | stream 2443-2505.5 s | 343-405.5 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46295023086-s2100-w3-L2 |
| s2100-w4-L2 | stream 2404-2471.5 s | 304-371.5 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 2 valid starts (window ends 67.5s): skip this moment |  | clip-46295023086-s2100-w4-L2 |
| s2100-w5-L2 | stream 2372-2432.3 s | 272-332.3 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 3 valid starts (window ends 60.3s): skip this moment |  | clip-46295023086-s2100-w5-L2 |
| s2400-w1-L2 | stream 2734-2797 s | 334-397 dense | FAIL | FAIL render: ValueError: dense cut: no start in 334-397s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 16, 'mid_word': 13, 'shown_strip_frozen': 0, 'silent': 3, 'no_speech': 0, 'valid': 0}) |  | clip-46295023086-s2400-w1-L2 |
| s2400-w2-L2 | stream 2856-2920.5 s | 456-520.5 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46295023086-s2400-w2-L2 |
| s2400-w3-L2 | stream 2550-2614.5 s | 150-214.5 dense | FAIL | FAIL render: ValueError: cam quality gate failed (the enhanced cam block does not beat plain lanczos): face fidelity 0.9080 is below 0.96 (the enhanced block drifts from the real face) |  | clip-46295023086-s2400-w3-L2 |
| s2400-w4-L2 | stream 2404-2470 s | 4-70 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 3 valid starts (window ends 66.0s): skip this moment |  | clip-46295023086-s2400-w4-L2 |
| s2400-w5-L2 | stream 2445-2506 s | 45-106 dense | FAIL | FAIL render: ValueError: envelope 83.1-106s is shorter than 25 s |  | clip-46295023086-s2400-w5-L2 |
| s3000-w1-L2 | stream 3463-3525.5 s | 463-525.5 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46295023086-s3000-w1-L2 |
| s3000-w2-L2 | stream 3204-3271.5 s | 204-271.5 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 2 valid starts (window ends 67.5s): skip this moment |  | clip-46295023086-s3000-w2-L2 |
| s3000-w3-L2 | stream 3497-3557.5 s | 497-557.5 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 11 valid starts (window ends 60.5s): skip this moment |  | clip-46295023086-s3000-w3-L2 |
| s3000-w4-L2 | stream 3109-3171.7 s | 109-171.7 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 47% of the whole clip window with no exclusions (need 50%) |  | clip-46295023086-s3000-w4-L2 |
| s3000-w5-L2 | stream 3537-3598 s | 537-598 dense | FAIL | FAIL render: ValueError: dense cut: no start in 537-598s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 17, 'mid_word': 9, 'shown_strip_frozen': 8, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46295023086-s3000-w5-L2 |
| s3172-w1-L2 | stream 3204-3270 s | 32-98 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 66.0s): skip this moment |  | clip-46295023086-s3172-w1-L2 |
| s3172-w2-L2 | stream 3468-3528.5 s | 296-356.5 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 60.5s): skip this moment |  | clip-46295023086-s3172-w2-L2 |
| s3172-w3-L2 | stream 3497-3557.5 s | 325-385.5 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 10 valid starts (window ends 60.5s): skip this moment |  | clip-46295023086-s3172-w3-L2 |
| s3172-w4-L2 | stream 3609-3675 s | 437-503 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 5 valid starts (window ends 66.0s): skip this moment |  | clip-46295023086-s3172-w4-L2 |
| s3172-w5-L2 | stream 3543-3606.6 s | 371-434.6 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 63.6s): skip this moment |  | clip-46295023086-s3172-w5-L2 |
| s600-w1-L2 | stream 948-1011.5 s | 348-411.5 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 42% of the whole clip window with no exclusions (need 50%) |  | clip-46295023086-s600-w1-L2 |
| s600-w3-L2 | stream 652-710 s | 52-110 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 41% of the whole clip window with no exclusions (need 50%) |  | clip-46295023086-s600-w3-L2 |
| s600-w4-L2 | stream 600-665.1 s | 0-65.1 dense | FAIL | FAIL render: ValueError: cam enhance: in-between frames show double edges with both the optical-flow and the nearest-frame mode (flow: keyframe fidelity 0.9589, in-between mean 0.9386 (min 0.8508); allowed drop 0.03 mean, 0.08 worst; nearest: keyframe fidelity 0.9589, in-between mean 0.9639 (min 0.8768); allowed drop 0.03 mean, 0.08 worst): refusing the clip |  | clip-46295023086-s600-w4-L2 |
| s600-w5-L2 | stream 855-921 s | 255-321 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 12% of the whole clip window with no exclusions (need 50%) |  | clip-46295023086-s600-w5-L2 |
| c8 | clip #8 | - | SKIP | find gave no candidate window |  |  |
| c4-plain-L2 | clip #4 | 0-35 | TIMEOUT | FAIL render: stage captions_check timed out after 10 min (budget for this stage) |  | clip-46295023086-c4-plain-L2 |
| s1200-w3-L2 | stream 1472-1537 s | 272-337 dense | TIMEOUT | FAIL render: stage captions_check timed out after 10 min (budget for this stage) |  | clip-46295023086-s1200-w3-L2 |
