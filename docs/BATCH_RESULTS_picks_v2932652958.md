# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/47517689890

**PASS 0 / FAIL 4 / SKIP 0 / CRASH 0 / TIMEOUT 0** out of 4

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 2
- no facecam: 2

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| pbeach1-c0 | stream 1174-1239 s | 0-65 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-65s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 0, 'mid_word': 0, 'shown_strip_frozen': 0, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47517689890-pbeach1-c0 |
| pbeach1-c1 | stream 1174-1239 s | 0-65 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-65s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 0, 'mid_word': 0, 'shown_strip_frozen': 0, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47517689890-pbeach1-c1 |
| pjl1-c0 | stream 124-179 s | 0-55 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47517689890-pjl1-c0 |
| pjl1-c1 | stream 124-179 s | 0-55 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47517689890-pjl1-c1 |
