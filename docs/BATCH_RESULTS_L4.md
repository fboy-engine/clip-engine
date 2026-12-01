# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/46574250466

**PASS 0 / FAIL 14 / SKIP 0 / CRASH 0 / TIMEOUT 1** out of 15

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 7
- cam benchmark: 2
- cam enhance: 2
- cam quality: 1
- captions: 1
- rendered output: 1
- timeout: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| s0-w5-L4 | stream 535-600 s | 535-600 dense | FAIL | FAIL render: ValueError: cam enhance: in-between frames show double edges with both the optical-flow and the nearest-frame mode (flow: keyframe fidelity 0.9442, in-between mean 0.9422 (min 0.8159); allowed drop 0.03 mean, 0.08 worst; nearest: keyframe fidelity 0.9442, in-between mean 0.9614 (min 0.8568); allowed drop 0.03 mean, 0.08 worst): refusing the clip |  | clip-46574250466-s0-w5-L4 |
| s1200-w1-L4 | stream 1200-1261.1 s | 0-61.1 dense | FAIL | FAIL render: ValueError: cam enhance: in-between frames show double edges with both the optical-flow and the nearest-frame mode (flow: keyframe fidelity 0.9320, in-between mean 0.9188 (min 0.7719); allowed drop 0.03 mean, 0.08 worst; nearest: keyframe fidelity 0.9320, in-between mean 0.9403 (min 0.8333); allowed drop 0.03 mean, 0.08 worst): refusing the clip |  | clip-46574250466-s1200-w1-L4 |
| s1200-w2-L4 | stream 1402-1467.6 s | 202-267.6 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no border and no frame edge to stop at): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46574250466-s1200-w2-L4 |
| s1800-w1-L4 | stream 2121-2182.5 s | 321-382.5 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 61.5s): skip this moment |  | clip-46574250466-s1800-w1-L4 |
| s1800-w4-L4 | stream 2054-2114.9 s | 254-314.9 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 27% of the whole clip window with no exclusions (need 30%) |  | clip-46574250466-s1800-w4-L4 |
| s2100-w1-L4 | stream 2443-2505.5 s | 343-405.5 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46574250466-s2100-w1-L4 |
| s2100-w5-L4 | stream 2372-2432.3 s | 272-332.3 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 3 valid starts (window ends 60.3s): skip this moment |  | clip-46574250466-s2100-w5-L4 |
| s2400-w1-L4 | stream 2734-2797 s | 334-397 dense | FAIL | FAIL render: ValueError: dense cut: no start in 334-397s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 16, 'mid_word': 13, 'shown_strip_frozen': 0, 'silent': 3, 'no_speech': 0, 'valid': 0}) |  | clip-46574250466-s2400-w1-L4 |
| s2400-w2-L4 | stream 2856-2920.5 s | 456-520.5 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46574250466-s2400-w2-L4 |
| s3000-w1-L4 | stream 3204-3271.5 s | 204-271.5 dense | FAIL | FAIL render: ValueError: cam quality gate failed in the benchmark: edge strength 15.06 is not higher than plain lanczos 15.64 |  | clip-46574250466-s3000-w1-L4 |
| s3000-w2-L4 | stream 3463-3525.5 s | 463-525.5 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46574250466-s3000-w2-L4 |
| s3000-w4-L4 | stream 3109-3171.7 s | 109-171.7 dense | FAIL | FAIL render: ValueError: rendered output gate failed (cam/chat/overlay pixels in the gameplay panel, or the cam block is not the cam): frame 1: the gameplay panel could not be traced back into the source (score -1.0 < 0.5) |  | clip-46574250466-s3000-w4-L4 |
| s3000-w5-L4 | stream 3537-3598 s | 537-598 dense | FAIL | FAIL render: ValueError: dense cut: no start in 537-598s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 17, 'mid_word': 9, 'shown_strip_frozen': 8, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46574250466-s3000-w5-L4 |
| s3172-w4-L4 | stream 3609-3675 s | 437-503 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 5 valid starts (window ends 66.0s): skip this moment |  | clip-46574250466-s3172-w4-L4 |
| s2100-w3-L4 | stream 2553-2614.5 s | 453-514.5 dense | TIMEOUT | FAIL render: stage captions_check timed out after 10 min (budget for this stage) |  | clip-46574250466-s2100-w3-L4 |
