# Batch results (dry run, nothing was uploaded)

Run: https://github.com/fboy-engine/clip-engine/actions/runs/46175980968

**PASS 0 / FAIL 13 / SKIP 1 / CRASH 0 / TIMEOUT 1** out of 15

Regression window (must pass): **MISSING**

Passing windows from overlapping stream times can be the same moment: watch them before using two.

## Not passed, by gate

- captions: 4
- cut planner: 4
- panel check: 2
- cam quality: 1
- find: 1
- grade: loudness -14 LUFS: 1
- timeout: 1
- tracking: 1

## Every window

| job | source | window in file (s) | result | gate line | grade | artifact |
|---|---|---|---|---|---|---|
| c1-dense | clip #1 | 0-37.6 dense | FAIL | FAIL render: ValueError: dense cut: no other valid start left after the tracking retries: skip this moment |  | clip-46175980968-c1-dense |
| c1-plain | clip #1 | 0-37.6 | FAIL | FAIL render: ValueError: panel check failed (the grade's own measurement, so this clip would fail the grade): 79.2% inside on 93.0% detected frames of 57 (needs >= 90%); cut at 2s, 2.5s, 5s, 6.5s, 13s, 14.5s, 15s, 20s, 20.5s, 23s, 23.5s (out/tracking.json has the numbers; the render-time tracker said 94.7%) |  | clip-46175980968-c1-plain |
| c3-dense | clip #3 | 0-60 dense | FAIL | FAIL render: ValueError: cam quality gate failed in the benchmark: edge strength 9.23 is not higher than plain lanczos 9.23 |  | clip-46175980968-c3-dense |
| c3-plain | clip #3 | 0-60 | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 67% of the speech seconds (need 80%); captions cover only 47% of the whole clip window with no exclusions (need 50%) |  | clip-46175980968-c3-plain |
| c4-dense | clip #4 | 0-35 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 72% of the speech seconds (need 80%) |  | clip-46175980968-c4-dense |
| c5-dense | clip #5 | 0-55.6 dense | FAIL | FAIL  loudness -14 LUFS: -16.9 LUFS (target -14), LRA 10.6, true peak -2.9 dBFS ; FAIL  ending: lands on a payoff, no mid-word cut: the clip ends in the middle of a word | GRADE: FAIL (2 failed, 1 warnings, 18 passed) | clip-46175980968-c5-dense |
| c5-plain | clip #5 | 0-55.6 | FAIL | FAIL render: ValueError: panel check failed (the grade's own measurement, so this clip would fail the grade): 75.7% inside on 98.6% detected frames of 71 (needs >= 90%); cut at 1.5s, 2s, 2.5s, 3s, 5.5s, 6s, 6.5s, 7s, 7.5s, 8s, 8.5s, 9s (out/tracking.json has the numbers; the render-time tracker said 90.2%) |  | clip-46175980968-c5-plain |
| c6-dense | clip #6 | 0-30 dense | FAIL | FAIL render: ValueError: dense cut: no start in 0-29.95s where the shown strip moves and speech follows with 25 s left: skip this moment ({'candidates': 0, 'mid_word': 0, 'shown_strip_frozen': 0, 'silent': 0, 'no_speech': 0, 'valid': 0}) |  | clip-46175980968-c6-dense |
| c6-plain | clip #6 | 0-30 | FAIL | FAIL render: ValueError: no start in 0-29.95s where the shown strip moves and speech or a loud peak follows with 25 s left: skip this moment ({'start_s': None, 'candidates': 50, 'mid_word': 0, 'shown_strip_frozen': 0, 'silent': 50, 'no_speech_or_peak': 0}) |  | clip-46175980968-c6-plain |
| c7-dense | clip #7 | 0-60 dense | FAIL | FAIL render: ValueError: dense cut: no word-end cut point 25-30 s after any of 8 valid starts (window ends 60.0s): skip this moment |  | clip-46175980968-c7-dense |
| c7-plain | clip #7 | 0-60 | FAIL | FAIL render: ValueError: tracking gate failed: subject inside the panel in 69.4% of sampled frames (needs >= 78%); sources {'person': 60.0, 'vehicle': 9.2, 'motion': 27.7, 'none': 3.1}; cut at [0.5, 1.0, 3.0, 4.0, 6.0, 6.5, 7.0, 8.5, 10.5, 11.5, 12.0, 12.5] (out/tracking.json has every sample) |  | clip-46175980968-c7-plain |
| c9-dense | clip #9 | 0-45 dense | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover 76% of the speech seconds (need 80%); captions cover only 33% of the whole clip window with no exclusions (need 50%) |  | clip-46175980968-c9-dense |
| c9-plain | clip #9 | 0-45 | FAIL | FAIL render: ValueError: captions check failed (out/captions_check.json has every word): captions cover only 31% of the whole clip window with no exclusions (need 50%) |  | clip-46175980968-c9-plain |
| c8 | clip #8 | - | SKIP | find gave no candidate window |  |  |
| c4-plain | clip #4 | 0-35 | TIMEOUT | FAIL render: stage captions_check timed out after 10 min (budget for this stage) |  | clip-46175980968-c4-plain |
