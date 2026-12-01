# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/46551948223

**PASS 3 / FAIL 28 / SKIP 0 / CRASH 0 / TIMEOUT 0** out of 31

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 14
- cam benchmark: 6
- captions: 4
- cam quality: 2
- grade: caption lane: 1
- tracking: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| s1200-r1g1-L2 | stream 1576-1649 s | 376-449 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46551948223-s1200-r1g1-L2 |
| s2400-r1w12-L2 | stream 2935-3000 s | 535-600 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46551948223-s2400-r1w12-L2 |
| s600-r1g1-L2 | stream 743-813 s | 143-213 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-46551948223-s600-r1g1-L2 |
| s0-r1g1-L2 | stream 0-70.6 s | 0-70.6 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1406, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at; rectangle aspect 0.48 is not a cam shape): pass cam_rect |  | clip-46551948223-s0-r1g1-L2 |
| s0-r1g2-L2 | stream 28-99.3 s | 28-99.3 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [1406, 0, 1920, 1080] (3 of 4 sides have no border and no frame edge to stop at; rectangle aspect 0.48 is not a cam shape): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1406, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at; rectangle aspect 0.48 is not a cam shape): pass cam_rect |  | clip-46551948223-s0-r1g2-L2 |
| s0-r1g3-L2 | stream 71-142 s | 71-142 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1407, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at; rectangle aspect 0.47 is not a cam shape): pass cam_rect |  | clip-46551948223-s0-r1g3-L2 |
| s0-r1g4-L2 | stream 472-549 s | 472-549 dense | FAIL | FAIL render: ValueError: dense cut: no start in 504.183-549s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 15, 'mid_word': 14, 'shown_strip_frozen': 0, 'silent': 1, 'no_speech': 0, 'valid': 0}) |  | clip-46551948223-s0-r1g4-L2 |
| s1200-r1g2-L2 | stream 1684-1763 s | 484-563 dense | FAIL | FAIL render: ValueError: cam quality gate failed (the enhanced cam block does not beat plain lanczos): blockiness 1.0095 is not lower than plain lanczos 1.0029 |  | clip-46551948223-s1200-r1g2-L2 |
| s1200-r1g3-L2 | stream 1721-1800 s | 521-600 dense | FAIL | FAIL render: ValueError: cam quality gate failed (the enhanced cam block does not beat plain lanczos): blockiness 1.0273 is not lower than plain lanczos 1.0250 |  | clip-46551948223-s1200-r1g3-L2 |
| s1200-r1w1-L2 | stream 1635-1698 s | 435-498 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [1347, 0, 1920, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at): pass cam_rect |  | clip-46551948223-s1200-r1w1-L2 |
| s1200-r1w6-L2 | stream 1258-1321.2 s | 58-121.2 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 63.2s): skip this moment |  | clip-46551948223-s1200-r1w6-L2 |
| s1200-r1w7-L2 | stream 1316-1380.2 s | 116-180.2 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 13% of the whole clip window with no exclusions (need 40%) |  | clip-46551948223-s1200-r1w7-L2 |
| s1800-r1g1-L2 | stream 2234-2334 s | 434-534 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 37% of the whole clip window with no exclusions (need 40%) |  | clip-46551948223-s1800-r1g1-L2 |
| s1800-r1w2-L2 | stream 2320-2383 s | 520-583 dense | FAIL | FAIL render: ValueError: dense cut: no start in 520-583s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 12, 'mid_word': 8, 'shown_strip_frozen': 4, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46551948223-s1800-r1w2-L2 |
| s1800-r1w4-L2 | stream 1837-1899.7 s | 37-99.7 dense | FAIL | FAIL  caption lane: on the seam, no text over text: text over text: Main/Main at 25.55s | GRADE: FAIL (1 failed, 1 warnings, 19 passed) | clip-46551948223-s1800-r1w4-L2 |
| s1800-r1w6-L2 | stream 2001-2063.5 s | 201-263.5 dense | FAIL | FAIL render: ValueError: dense cut: no start in 201-263.5s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 41, 'mid_word': 32, 'shown_strip_frozen': 9, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46551948223-s1800-r1w6-L2 |
| s2100-r1g1-L2 | stream 2491-2567 s | 391-467 dense | FAIL | FAIL render: ValueError: dense cut: no start in 391-467s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 125, 'mid_word': 83, 'shown_strip_frozen': 10, 'silent': 32, 'no_speech': 0, 'valid': 0}) |  | clip-46551948223-s2100-r1g1-L2 |
| s2100-r1w6-L2 | stream 2639-2700 s | 539-600 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46551948223-s2100-r1w6-L2 |
| s2400-r1w5-L2 | stream 2789-2855 s | 389-455 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): 3 unresolved disagreement(s): ocr has ['on'] but the speech gap is 0.10 s; ocr has ['you', 'know'] but the speech gap is 0.08 s; ocr has ['the'] but the speech gap is 0.10 s |  | clip-46551948223-s2400-r1w5-L2 |
| s3000-r1g1-L2 | stream 3257-3356 s | 257-356 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46551948223-s3000-r1g1-L2 |
| s3000-r1g2-L2 | stream 3391-3477 s | 391-477 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46551948223-s3000-r1g2-L2 |
| s3000-r1w10-L2 | stream 3031-3096.4 s | 31-96.4 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [0, 0, 1920, 1080] (no straight border found around the face (a face alone is not a cam); 4 of 4 sides have no border and no frame edge to stop at; rectangle covers 100.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [0, 0, 1826, 1080] (3 of 4 sides have no stable edge and no frame edge to stop at; rectangle covers 95.1% of the frame (a cam is 1.2-42%)): pass cam_rect |  | clip-46551948223-s3000-r1w10-L2 |
| s3000-r1w2-L2 | stream 3342-3405 s | 342-405 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46551948223-s3000-r1w2-L2 |
| s3172-r1g1-L2 | stream 3701-3772 s | 529-600 dense | FAIL | FAIL cam-bench: CamNotConfident: no confident cam: best candidate [94, 92, 1920, 1080] (rectangle covers 87.0% of the frame (a cam is 1.2-42%)): pass cam_rect \| stable-overlay fallback: no confident cam: best candidate [0, 93, 1450, 1080] (rectangle covers 69.0% of the frame (a cam is 1.2-42%)): pass cam_rect |  | clip-46551948223-s3172-r1g1-L2 |
| s3172-r1w10-L2 | stream 3666-3729.5 s | 494-557.5 dense | FAIL | FAIL render: ValueError: dense cut: no start in 494-557.5s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 8, 'mid_word': 4, 'shown_strip_frozen': 4, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46551948223-s3172-r1w10-L2 |
| s600-r1g2-L2 | stream 855-922.5 s | 255-322.5 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 12% of the whole clip window with no exclusions (need 40%) |  | clip-46551948223-s600-r1g2-L2 |
| s600-r1g3-L2 | stream 894-962 s | 294-362 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 3 valid starts (window ends 68.0s): skip this moment |  | clip-46551948223-s600-r1g3-L2 |
| s600-r1g4-L2 | stream 997-1093 s | 397-493 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 5 valid starts (window ends 96.0s): skip this moment |  | clip-46551948223-s600-r1g4-L2 |
| s600-r1w11-L2 | stream 1137-1200 s | 537-600 dense | FAIL | FAIL render: ValueError: tracking gate failed: subject inside the panel in 33.3% of sampled frames (needs >= 66%); sources {'person': 5.9, 'vehicle': 0.0, 'motion': 76.5, 'none': 17.6}; cut at [1.5, 2.0, 3.0, 3.5, 6.5, 7.0, 7.5, 8.0, 8.5, 9.5, 10.0, 10.5] (out/tracking.json has every sample) |  | clip-46551948223-s600-r1w11-L2 |
| s600-r1w2-L2 | stream 1079-1142 s | 479-542 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46551948223-s600-r1w2-L2 |
| s600-r1w3-L2 | stream 695-757 s | 95-157 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 7 valid starts (window ends 62.0s): skip this moment |  | clip-46551948223-s600-r1w3-L2 |
