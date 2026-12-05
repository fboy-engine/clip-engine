# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/47546711191

**PASS 2 / FAIL 8 / SKIP 0 / CRASH 0 / TIMEOUT 1** out of 11

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 2
- cam quality: 1
- captions: 1
- grade: caption lane: 1
- no facecam: 1
- panel check: 1
- timeout: 1
- tracking: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| pdoor-c0 | stream 8289-8359 s | 0-70 dense | PASS |  | GRADE: PASS (0 failed, 0 warnings, 21 passed) | clip-47546711191-pdoor-c0 |
| psink-c0 | stream 8383-8448 s | 0-65 dense | PASS |  | GRADE: PASS (0 failed, 0 warnings, 21 passed) | clip-47546711191-psink-c0 |
| pbeach-c0 | stream 1188-1258 s | 0-70 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-70s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 0, 'mid_word': 0, 'shown_strip_frozen': 0, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47546711191-pbeach-c0 |
| pcar-c0 | stream 899-969 s | 0-70 dense | FAIL | FAIL render: ValueError: cam quality gate failed (the enhanced cam block does not beat plain lanczos): face fidelity 0.8990 is below 0.96 (the enhanced block drifts from the real face) |  | clip-47546711191-pcar-c0 |
| pglasses-c0 | stream 746-816 s | 0-70 dense | FAIL | FAIL render: ValueError: tracking gate failed: subject inside the panel in 63.6% of sampled frames (needs >= 78%); sources {'person': 56.7, 'vehicle': 0.0, 'motion': 38.3, 'none': 5.0}; cut at [0.5, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0, 6.5, 8.0, 8.5, 9.0, 9.5] (out/tracking.json has every sample) |  | clip-47546711191-pglasses-c0 |
| pgun-c0 | stream 4320-4390 s | 0-70 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-70s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 75, 'mid_word': 51, 'shown_strip_frozen': 24, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47546711191-pgun-c0 |
| pjl-c0 | stream 8513-8582 s | 0-69 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 41% of the whole clip window with no exclusions (need 50%) |  | clip-47546711191-pjl-c0 |
| pliv-c0 | stream 8582-8652 s | 0-70 dense | FAIL | FAIL  caption lane: on the seam, no text over text: text over text: Main/Main at 5.6s | GRADE: FAIL (1 failed, 2 warnings, 18 passed) | clip-47546711191-pliv-c0 |
| ppool-c0 | stream 9895-9965 s | 0-70 dense | FAIL | FAIL render: ValueError: panel check failed (the grade's own measurement, so this clip would fail the grade): 77.3% inside on 88.0% detected frames of 50 (needs >= 90%); cut at 0.5s, 1s, 1.5s, 11.5s, 12.5s, 14.5s, 16s, 16.5s, 17s, 18s (out/tracking.json has the numbers; the render-time tracker said 97.7%) |  | clip-47546711191-ppool-c0 |
| pwall-c0 | stream 9057-9127 s | 0-70 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47546711191-pwall-c0 |
| pkit-c0 | stream 8448-8513 s | 0-65 dense | TIMEOUT | The job has exceeded the maximum execution time of 50m0s |  |  |
