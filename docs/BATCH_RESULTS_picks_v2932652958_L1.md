# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/47518064623

**PASS 0 / FAIL 4 / SKIP 0 / CRASH 0 / TIMEOUT 0** out of 4

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 2
- no facecam: 2

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| pbeach1-c0-L1 | stream 1161-1251.5 s | 0-90.5 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-90.5s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 0, 'mid_word': 0, 'shown_strip_frozen': 0, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47518064623-pbeach1-c0-L1 |
| pbeach1-c1-L1 | stream 1161-1251.5 s | 0-90.5 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-90.5s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 0, 'mid_word': 0, 'shown_strip_frozen': 0, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47518064623-pbeach1-c1-L1 |
| pjl1-c0-L1 | stream 106-196.5 s | 0-90.5 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47518064623-pjl1-c0-L1 |
| pjl1-c1-L1 | stream 106-196.5 s | 0-90.5 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47518064623-pjl1-c1-L1 |
