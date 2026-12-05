# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/47552522936

**PASS 0 / FAIL 9 / SKIP 0 / CRASH 0 / TIMEOUT 0** out of 9

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- cut planner: 3
- cam quality: 2
- no facecam: 2
- captions: 1
- tracking: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| pbeach-c0-L1 | stream 1188-1278 s | 0-90 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-90s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 0, 'mid_word': 0, 'shown_strip_frozen': 0, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47552522936-pbeach-c0-L1 |
| pcar-c0-L1 | stream 899-989 s | 0-90 dense | FAIL | FAIL render: ValueError: cam quality gate failed (the enhanced cam block does not beat plain lanczos): face fidelity 0.9176 is below 0.95 (the enhanced block drifts from the real face) |  | clip-47552522936-pcar-c0-L1 |
| pglasses-c0-L1 | stream 746-836 s | 0-90 dense | FAIL | FAIL render: ValueError: tracking gate failed: subject inside the panel in 69.6% of sampled frames (needs >= 72%); sources {'person': 60.0, 'vehicle': 10.9, 'motion': 20.0, 'none': 9.1}; cut at [2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 11.0, 11.5, 13.5, 14.0, 14.5] (out/tracking.json has every sample) |  | clip-47552522936-pglasses-c0-L1 |
| pgun-c0-L1 | stream 4320-4410 s | 0-90 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-90s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 99, 'mid_word': 65, 'shown_strip_frozen': 34, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-47552522936-pgun-c0-L1 |
| pjl-c0-L1 | stream 8513-8582 s | 0-69 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 41% of the whole clip window with no exclusions (need 45%) |  | clip-47552522936-pjl-c0-L1 |
| pkit-c0-L1 | stream 8448-8513 s | 0-65 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 1 valid starts (window ends 65.0s): skip this moment |  | clip-47552522936-pkit-c0-L1 |
| pliv-c0-L1 | stream 8582-8672 s | 0-90 dense | FAIL | FAIL render: ValueError: cam quality gate failed (the enhanced cam block does not beat plain lanczos): face fidelity 0.9354 is below 0.95 (the enhanced block drifts from the real face) |  | clip-47552522936-pliv-c0-L1 |
| ppool-c0-L1 | stream 9895-9985 s | 0-90 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47552522936-ppool-c0-L1 |
| pwall-c0-L1 | stream 9057-9147 s | 0-90 dense | FAIL | FAIL cam-bench: ValueError: no facecam verified in the cam zone: no real crops to benchmark |  | clip-47552522936-pwall-c0-L1 |
