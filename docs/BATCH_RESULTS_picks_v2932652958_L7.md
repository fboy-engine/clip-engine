# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/47566552259

**PASS 0 / FAIL 4 / SKIP 0 / CRASH 0 / TIMEOUT 0** out of 4

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- no facecam: 2
- cam enhance: 1
- grade: caption lane: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| pbeach-c0-L7 | stream 1188-1318 s | 0-130 dense | FAIL | FAIL  caption lane: on the seam, no text over text: text over text: Main/Main at 22.1s | GRADE: FAIL (1 failed, 0 warnings, 20 passed) | clip-47566552259-pbeach-c0-L7 |
| pglasses-c0-L7 | stream 746-876 s | 0-130 dense | FAIL | FAIL render: ValueError: cam enhance: in-between frames show double edges with both the optical-flow and the nearest-frame mode (flow: keyframe fidelity 0.9054, in-between mean 0.9134 (min 0.7730); allowed drop 0.03 mean, 0.08 worst; nearest: keyframe fidelity 0.9054, in-between mean 0.9498 (min 0.8192); allowed drop 0.03 mean, 0.08 worst): refusing the clip |  | clip-47566552259-pglasses-c0-L7 |
| pgun-c0-L7 | stream 4320-4450 s | 0-130 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47566552259-pgun-c0-L7 |
| pwall-c0-L7 | stream 9057-9187 s | 0-130 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47566552259-pwall-c0-L7 |
