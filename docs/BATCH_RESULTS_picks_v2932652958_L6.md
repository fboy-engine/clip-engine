# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/47564284178

**PASS 1 / FAIL 4 / SKIP 0 / CRASH 0 / TIMEOUT 0** out of 5

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- no facecam: 2
- captions: 1
- panel check: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| pcar-c0-L6 | stream 911-1001 s | 0-90 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-47564284178-pcar-c0-L6 |
| pbeach-c0-L6 | stream 1200-1290 s | 0-90 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): 1 unresolved disagreement(s): ocr has ['the'] but the speech gap is 0.04 s |  | clip-47564284178-pbeach-c0-L6 |
| pglasses-c0-L6 | stream 758-848 s | 0-90 dense | FAIL | FAIL render: ValueError: panel check failed (the grade's own measurement, so this clip would fail the grade): 59.6% inside on 87.0% detected frames of 54 (needs >= 60%); cut at 0.5s, 1.5s, 2s, 2.5s, 3s, 3.5s, 4s, 5.5s, 6s, 6.5s, 7s, 7.5s (out/tracking.json has the numbers; the render-time tracker said 63.9%) |  | clip-47564284178-pglasses-c0-L6 |
| pgun-c0-L6 | stream 4332-4422 s | 0-90 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47564284178-pgun-c0-L6 |
| pwall-c0-L6 | stream 9069-9159 s | 0-90 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47564284178-pwall-c0-L6 |
