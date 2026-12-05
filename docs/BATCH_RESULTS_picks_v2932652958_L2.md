# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/47555559528

**PASS 3 / FAIL 6 / SKIP 0 / CRASH 0 / TIMEOUT 0** out of 9

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 3
- cam quality: 1
- no facecam: 1
- panel check: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| pkit-c0-L2 | stream 8452-8513 s | 0-61 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-47555559528-pkit-c0-L2 |
| pliv-c0-L2 | stream 8586-8656 s | 0-70 dense | PASS |  | GRADE: PASS (0 failed, 1 warnings, 20 passed) | clip-47555559528-pliv-c0-L2 |
| ppool-c0-L2 | stream 9899-9969 s | 0-70 dense | PASS |  | GRADE: PASS (0 failed, 0 warnings, 21 passed) | clip-47555559528-ppool-c0-L2 |
| pbeach-c0-L2 | stream 1192-1262 s | 0-70 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-69.95s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 0, 'mid_word': 0, 'shown_strip_frozen': 0, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47555559528-pbeach-c0-L2 |
| pcar-c0-L2 | stream 903-973 s | 0-70 dense | FAIL | FAIL render: ValueError: cam quality gate failed (the enhanced cam block does not beat plain lanczos): face fidelity 0.9145 is below 0.94 (the enhanced block drifts from the real face) |  | clip-47555559528-pcar-c0-L2 |
| pglasses-c0-L2 | stream 750-820 s | 0-70 dense | FAIL | FAIL render: ValueError: panel check failed (the grade's own measurement, so this clip would fail the grade): 68.1% inside on 92.2% detected frames of 51 (needs >= 80%); cut at 6.5s, 7s, 7.5s, 8s, 8.5s, 13.5s, 16.5s, 18.5s, 20s, 20.5s, 22s, 22.5s (out/tracking.json has the numbers; the render-time tracker said 77.3%) |  | clip-47555559528-pglasses-c0-L2 |
| pgun-c0-L2 | stream 4324-4394 s | 0-70 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-70s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 78, 'mid_word': 64, 'shown_strip_frozen': 14, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47555559528-pgun-c0-L2 |
| pjl-c0-L2 | stream 8517-8582 s | 0-65 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 2 valid starts (window ends 65.0s): skip this moment |  | clip-47555559528-pjl-c0-L2 |
| pwall-c0-L2 | stream 9061-9131 s | 0-70 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47555559528-pwall-c0-L2 |
