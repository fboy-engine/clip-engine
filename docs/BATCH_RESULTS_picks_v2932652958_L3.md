# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/47558567973

**PASS 0 / FAIL 6 / SKIP 0 / CRASH 0 / TIMEOUT 0** out of 6

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 2
- cam enhance: 1
- cam quality: 1
- no facecam: 1
- panel check: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| pbeach-c0-L3 | stream 1188-1298 s | 0-110 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-47558567973-pbeach-c0-L3 |
| pcar-c0-L3 | stream 899-1009 s | 0-110 dense | FAIL | FAIL render: ValueError: cam quality gate failed in the benchmark: edge strength 11.29 is not higher than plain lanczos 11.41 |  | clip-47558567973-pcar-c0-L3 |
| pglasses-c0-L3 | stream 746-856 s | 0-110 dense | FAIL | FAIL render: ValueError: panel check failed (the grade's own measurement, so this clip would fail the grade): 60.4% inside on 96.4% detected frames of 55 (needs >= 75%); cut at 0s, 0.5s, 2s, 2.5s, 3s, 3.5s, 4s, 4.5s, 5s, 10s, 13s, 13.5s (out/tracking.json has the numbers; the render-time tracker said 69.6%) |  | clip-47558567973-pglasses-c0-L3 |
| pgun-c0-L3 | stream 4320-4430 s | 0-110 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-110s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 115, 'mid_word': 79, 'shown_strip_frozen': 36, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47558567973-pgun-c0-L3 |
| pjl-c0-L3 | stream 8513-8582 s | 0-69 dense | FAIL | FAIL render: ValueError: cam enhance: in-between frames show double edges with both the optical-flow and the nearest-frame mode (flow: keyframe fidelity 0.9117, in-between mean 0.8549 (min 0.6785); allowed drop 0.03 mean, 0.08 worst; nearest: keyframe fidelity 0.9117, in-between mean 0.9310 (min 0.7614); allowed drop 0.03 mean, 0.08 worst): refusing the clip |  | clip-47558567973-pjl-c0-L3 |
| pwall-c0-L3 | stream 9057-9167 s | 0-110 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47558567973-pwall-c0-L3 |
