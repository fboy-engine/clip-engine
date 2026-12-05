# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/47561667738

**PASS 1 / FAIL 5 / SKIP 0 / CRASH 0 / TIMEOUT 0** out of 6

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- no facecam: 2
- panel check: 2
- cam quality: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| pjl-c0-L5 | stream 8513-8582 s | 0-69 dense | PASS |  | GRADE: PASS (0 failed, 0 warnings, 21 passed) | clip-47561667738-pjl-c0-L5 |
| pbeach-c0-L5 | stream 1188-1308 s | 0-120 dense | FAIL | FAIL render: ValueError: panel check failed (the grade's own measurement, so this clip would fail the grade): 63.8% inside on 96.7% detected frames of 60 (needs >= 65%); cut at 0s, 0.5s, 13s, 16.5s, 17s, 17.5s, 18s, 19s, 19.5s, 20s, 21s, 21.5s (out/tracking.json has the numbers; the render-time tracker said 55.0%) |  | clip-47561667738-pbeach-c0-L5 |
| pcar-c0-L5 | stream 899-1019 s | 0-120 dense | FAIL | FAIL render: ValueError: cam quality gate failed in the benchmark: edge strength 12.68 is not higher than plain lanczos 13.07 |  | clip-47561667738-pcar-c0-L5 |
| pglasses-c0-L5 | stream 746-866 s | 0-120 dense | FAIL | FAIL render: ValueError: panel check failed (the grade's own measurement, so this clip would fail the grade): 60.4% inside on 96.4% detected frames of 55 (needs >= 65%); cut at 0s, 0.5s, 2s, 2.5s, 3s, 3.5s, 4s, 4.5s, 5s, 10s, 13s, 13.5s (out/tracking.json has the numbers; the render-time tracker said 69.6%) |  | clip-47561667738-pglasses-c0-L5 |
| pgun-c0-L5 | stream 4320-4440 s | 0-120 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47561667738-pgun-c0-L5 |
| pwall-c0-L5 | stream 9057-9177 s | 0-120 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47561667738-pwall-c0-L5 |
