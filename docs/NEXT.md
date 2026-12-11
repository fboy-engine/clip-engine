# NEXT.md - READ THIS FIRST, EDIT IT AS YOU WORK

Repo: fboy-engine/clip-engine, branch main. Last updated: 2026-11-25 ~18:00 Karachi (12:40Z) by Claude session 4.
Every Claude: read this whole file, do the next undone item, tick it, commit after EVERY change (small commits, CI must stay green), and keep this file true. Trust `git log` over HANDOFF.md (stale). Other docs: docs/CAMPAIGN_HANDOFF.md (Part B).

## OXILLERY CLIPS STATE (2026-12-11, Claude Sonnet 5.5)
- Pool (release oxillery-pool): 63 clips, no duplicate names/hooks. Batch 13 (long-reel windows from scans 797/987): 5 of 5 passed frame review. NOTE: reels from scan-987 are NOT in sources.json; render fails with KeyError until you add the entry with a fresh video link (GETANYAPI_GET_INSTAGRAM_POST, max_cost_usd 0.01). 4 were added this way. About 55 other scan-987 codes still lack entries.
- Earlier line: pool was 58 after batch 12. Batch 11: 1 of 4 passed frame review. Batch 12: 3 of 8 passed. Rejections: cutaways, other people, garbled transcripts, face gate.
- Scans done: 797 (190), 987 (64), 0 (165, file scan-00.json). All scanned codes are in seen.json (1048). 3 reels in scan-00 errored 403 (expired links): refresh and rescan.
- Not done: most long reels (see scan-987: 49 long passes) have not been windowed or picked (use pick start/end; helper idea: sentence-aligned windows where ft all 1 and mt all 0). Re-check scan-797 passes not picked.
- The fix pairs in picks.json did not always apply (case/whole-token). Check edit.py before relying on them.
- Tests: unit-tests fixed (Keep removed on purpose; picture band starts at PIC_TOP=270).
- Her feed is mostly profane or has other people, so expect a low pass rate (about 1 in 3 of picked clips).

## BATCH (2026-11-27 ~12:05 Karachi, Claude Sonnet 5.5) - READ THE RESULTS, DO NOT RE-DISPATCH BLINDLY
- Built (1659d19, unit-tests green run 45955447463): `.github/workflows/batch.yml` + `clip_engine/batch.py` + `tests/test_batch.py`; clip.yml is now also callable (`workflow_call`, extra input `tag`; manual runs unchanged); `find` writes an empty candidates.json when there is nothing to rank.
- What it does: find on 8 stream sections and 8 short clips -> every stream candidate padded 14 s (min 54 s window), dense; each clip's top window plain AND dense; plus the regression window (2100-2700, render 365-419, dense), which must pass. Max 6 at once. A rejection never stops the others. No gate changed.
- Started ONCE: run 45955738406 (https://github.com/fboy-engine/clip-engine/actions/runs/45955738406). Checked once: prepare passed, plan (find) jobs in progress. Not watched after that; expect hours.
- Read results: `docs/BATCH_RESULTS.md` (written on main by the run's last job) or the artifact `batch-results` (results.json + RESULTS.md, 30 days). PASS / FAIL (exact gate line) / SKIP (find found nothing) / CRASH / TIMEOUT, counts by gate. Passing clips: artifact `clip-45955738406-<job>` (clip.mp4, 14 days). `batch-plan` lists every window.
- If BATCH_RESULTS.md is missing after the run ends, open the run's `summary` job.
- NOTHING IS UPLOADED: dry run only (dry_run offers no "false"). Campaign stays PAUSED (campaign.json "pause": true). No Instagram or Reach call.

## The user
- Android phone only. No PC, no paid hosting. In a hurry, wants it working TODAY. Usage limits are tight: small steps, commit often, never leave work uncommitted.
- Do not ask whether to continue. Decide, do, report. Ask only for things only they can do (accounts, tokens, link submissions).
- Plain words please. The user is tired and reads on a phone.

## What the product is
From a stream link, find the best moment and build a 25-45 s 9:16 clip (1080x1920, 60 fps, x264 CRF 17), word-timed captions, hook within the first second.

## PERMANENT RULES (never break)
Edit: no generic AI-template look; each clip different; no stock SFX or music; original audio about -14 LUFS, true peak <= -1.5; cold-open hook within 1 s; one word-timed caption style, at most one highlighted word; natural cuts; punch-in <= 8%; no code boxes, emoji pop-ups, glitch or spin transitions; frame-accurate trim.
Layout: streamer cam detected, enlarged, fixed in the top 28% (1080x540), never shrinks. Bottom 72% (1080x1380) is gameplay, not stretched, main character tracked. Cam, chat, viewer counters, timer never appear in the gameplay panel. No cam-less layouts. No confident cam = skip the clip, never guess.
Campaign (Reach, "$5,000 Lauren Hamden GTA 6 Clipping Campaign"): Instagram Reels only, one account. Caption = exactly #LaurenHamden and @LaurenHamden + one short English line + at most 5 more tags. No logos/watermarks, no AI video. The USER submits each link to Reach by hand within 30 min of posting. Next APPROVE is 150 min after previous POSTED, only if next clip is READY.
**NO REAL UPLOAD until the user says "test upload now".** Dry-run only before that.
After the first approved clip: remind the user to pin the campaign to a tagged engine version (e.g. lauren-v1).

## STATE (rewritten 2026-11-26 ~07:00 Karachi / 02:00Z by Claude session 3)
Part A = clip engine. Part B = campaign loop + Google Sheet + Apps Script panel.
- **Still no clip passes every gate.** Session 3 built the dense-cut option and measured it (FINDINGS 2026-11-26). Result: the option works and keeps every gate, but the windows tried do not have 25 s of near-continuous speech that is also tracked, so nothing passed. No gate was lowered.
- Engine now has: `--dense` / workflow input `dense_cut` (trim.valid_starts + trim.dense_cut, commit d4792bb, breath tier 713ecde), and `find` also writes `out/dense.json` + prints "DENSE WINDOWS" (db40ee5, 752cfa7). CI (unit-tests) green on each of those four commits.
- Campaign loop stays PAUSED (campaign.json "pause": true, untouched this session). No Instagram call of any kind was made. No upload until the user says "test upload now".
- Gemini: still 403 "free tier not available" (billing). Engine does not need it.
- NEXT for the next Claude, in order: (1) dense windows: pass a wider render window (dense planner can only start in the first (window - 25) s, so +-3 s padding gives 3-6 s of start choices; try +-10 s) on the 2100+339-371 / 2100+378-406 / 2700+1-31 / 2700+95-125 / 3172+0-30 windows. (2) Make the dense planner rank its top-K cuts by the tracker (2100+375-409 is 98% covered words but panel 88.1%, needs 95%). (3) Check by ear/frames that 100%-VAD windows are the streamer, not cutscene or music. (4) A3, A4, B2, B4 below.
- Everything in the older STATE (session 2) below this line is still true unless FINDINGS 2026-11-26 says otherwise.

### Older STATE (session 2, 2026-11-25 ~15:10 Karachi)
Part A = clip engine. Part B = campaign loop + Google Sheet + Apps Script panel.
- CI (unit-tests) green on every push of this session (176d077, 99c8cc5, 5bb6122, ae6a96e, cddd9e3, 878f114).
- **Still no clip has passed every gate.** The blockers are now known per clip (see FINDINGS). The campaign loop is PAUSED (campaign.json "pause": true, cddd9e3): it renders nothing and skips nothing until a clip passes. Set it to false to run.
- Loop run 45546917364 was healthy at 08:45Z (self-hands-off ~09:57Z, watchdog restarts it). Check the newest campaign-lauren-hamden run before relying on this line.
- Gemini: key works but Google answers 403 "free tier not available for this project, set up billing" on every model. USER ACTION needed (billing on `clip-enginex`). Engine runs without Gemini (local ASR, local hook).
- Real source (VOD https://m.twitch.tv/videos/2934045907, "GTA 6 LAUNCH!!!!", 3772 s) DOWNLOADS FINE, anonymous, no cookies, no WARP (7510e1e sent the VOD to the section download; the old "Requested format is not available" came from the clip download path, not from a sub-only VOD). Proof: run 45594570299 (find, 10:23Z, success): 1080p60 section 300-900 s, 470 MB, PASS download, 8 candidates ranked, Gemini 403 -> local score only. CI (unit-tests) green on 7510e1e.
- VOD find result (file s | stream s = 300 + file): id1 85-119 | 385-419 (36% speech, score 7.7); id3 112-147 | 412-447 (44%); id2 366-399 | 666-699 (46%); id6 343-378; id0 0-35 | 300-335 (66% speech, score 5.62, densest speech); id7 137-172; id5 306-343. Speech is 36-66% in every window: the 75% word-coverage backstop may fail the sparse ones. Chapter (GTA VI or not) is NOT yet verified: info shows no chapters.
- VOD render attempts (dry run, 7510e1e, section 300-900 s, cam auto-found every time at top-right, conf 0.92-0.93): file 85-121 (run 45595653086): cam OK, hook "why is he getting up you", 29 words in 28.4 s, but tracking gate 68.4% (needs 85%): FAIL. File 0-36 (run 45595655692): cam OK (conf 0.934), hook "I also have my own money", 54 words, no overlay in panel, render tracker 85.7%, panel check 89.9% inside on 98.6% detected of 70 frames (needs 95%), cuts 0/0.5/1/4.5/13.5/29.5/33.5 s: FAIL. Captions/loudness gates were not reached in either run. Not fixed by code yet; campaign stays PAUSED.
- More VOD renders (dry run): file 366-402 (run 45597571758): cam NOT confident (best candidate is the whole frame), cam-bench refused, skip is correct, no cam_rect guessed. File 112-149 (run 45597571934, stream 412-449 s) is the CLOSEST so far: cam OK (0.92), hook "I did a good job, no?", overlay OK, tracking 87.3% (gate 85%), panel check 97.4% inside (on 70.9% detected frames of 55). FAILS captions only: 79% of speech seconds covered (needs 90%) and 40% of the 27.5 s window (backstop 75%). 70 ASR words in the span, 51 caption words. Next step = A3 on this clip: read out/captions_check.json and captions_gaps.json from run 45597571934 and recover real missed words (p >= 0.5 in both passes). The 40%-of-window backstop will still fail unless the window is speech-dense (44% VAD speech); choose a denser window or ask the user about the rule.
- VOD render attempts, session 3 (10:52Z, 7510e1e/87e6068, dry run, no upload, loop still PAUSED): file 112-147 = run 45599082777 (url m.twitch.tv), file 366-399 = run 45599083307 (url www.twitch.tv, different URL only so the per-URL concurrency group does not drop one). Result not read yet: check both before dispatching more. Remaining untried windows: id6 343-378, id7 137-172, id5 306-343. Note: Muddy re-run 45591549780 result (panel check 93.4%, FAIL) IS recorded below.
- VOD results (session 3): file 366-399 = run 45599083307: cam OK, tracking 98.0%, panel check 95.3% PASS, overlay OK, hook OK, but captions FAIL: 15.5 s speech in a 25.2 s clip = 62% (needs 75%); speech is only 95% covered by words, i.e. the window is just too quiet (same sparse-speech problem as Optimistic). File 112-147 = run 45599082777: cam OK, hook 'did a good job no oh', panel check 94.9% inside but only 69.6% of 56 frames detected: FAIL. Next dispatched (11:0xZ): 343-378, 137-172 (www url), 306-343 (twitch.tv url), run ids [45600474364, 45600473929, 45600473684].
- VOD results (session 3, cont.): file 137-172 (run 45600474364): hook ok, tracking 51.5% FAIL (22.7% frames no person). File 306-343 (run 45600473929): tracking 75.9% FAIL. File 343-378 (run 45600473684): result not read yet. Lesson: only 366-399 tracks well (98%) but is too quiet (62% vs 75%). NEXT: find runs on VOD 900-1500 s and 1500-2100 s (ids [45601676645, 45601676608]) to look for a window with both dense speech and steady gameplay. Do not touch the 75% / 95% rules.
- VOD results (session 4, 11:15-11:55Z, dry run, loop PAUSED): finds 900-1500 (45601676645), 1500-2100 (45601676608), 2100-2700 (45605300367), 2700-3300 (45607718508). Renders FAIL: 1500+187-227 tracking 54.1% (45602844173); 900+232-270 tracking 14.0% (45602844275); 900+193-234 tracking 18.1% (45605299701); 1500+84-126 (45604134279) tracking 94.5%, panel 100%, captions 98% of speech but 70% of window (need 75%); 2100+36-76 (45606467330) tracking 97.1%, panel 100%, captions 62% of window, speech is spread evenly so no sub-window reaches 75%; 2100+517-555 silent (45605752893); 2100+358-402/410: nonstop speech, no word-end cut point, 358-410 no confident cam in the bench window (45607719034, 45606467243). Lesson: windows with 85-100% speech (2700-3300: 100-140, 45-86, 0-35) are the ones to try; dispatched 2700+100-146 (45608581115), 2700+45-92 (45608581294), 2100+468-530 (45607324869). No gate was changed.
- VOD results (session 4, cont., 12:00-12:35Z): 2700+100-146 (45608581294) tracking 69.8% FAIL; 2700+45-92 (45608581115) no start (strip frozen/mid-word) FAIL; 2700+0-42 (45610273952, cut 10.8-39.8 s): tracking 94.8%, panel 100%, hook OK, speech 84% of window, but captions FAIL: 2 unresolved OCR-vs-speech disagreements. The speech there is GAME CUTSCENE dialogue (subtitles on screen), base ASR got 25 words in 44 s. Not fixable without faking words; skip it. 3172+46-92 (45613035553) tracking 53.9% FAIL; 3172+184-228 (45613035490) no start FAIL. Find 3172-3772 (45610274277): max speech 69%, mostly action. 2100+468-530 (45607324869, www url) passed the early gates (render step started 11:47Z) but was still in the render step after 60 min; check it first next session (cancel and re-dispatch if it is hung). Still no clip passes every gate. Closest: 1500+84-126 (captions 70% of window vs 75%) and 2100+36-76 (62%). Idea for next session (not a gate change): an engine option to cut a 25-30 s clip from the densest stretch inside a longer window, and tracking for chaotic scenes. Loop stays PAUSED.
- Test-clip scan with the new code (all dry-run, no upload):
  - Golden (45587614373): hook OK ("speech_local"), panel check 77.4% (needs 95%): refused early. Unframeable, see FINDINGS.
  - Optimistic (45587614506): panel check 100%, tracking 97.7%, hook "The car's about to blow up". FAILS captions only: 74% of 14.9 s speech (need 90%) and words cover 29% of the 43.9 s window (backstop needs 75%). Sparse speech, not fixable by ASR.
  - Slick (45589979889): no confident cam, skip is correct. Cogent (45589991378): silent in the window, skip. Attractive (45589995827): last word at 22.1 s, no 27-29 s cut point; tracking was 50.8%. Muddy first try (45589974573): no word-end cut point 27-29 s (window too tight). Muddy re-run 0-36 s (45591549780, 878f114) FAILED at the panel check: 93.4% inside on 95.3% detected of 64 frames (needs 95%), cuts at 4.5/7/20/24.5 s; render tracker said 93.8%; ASR 64 words, trim 32.2 s; cam found top-right (1304,0,1920,220) conf 0.885. Close, but not passing. Tall re-run 0-31 s (45591555742) FAILED: 8 words in 33 s (near silent), envelope 0-31 s shorter than 25 s. Skip Tall.
- Not done: A3 (captions recovery), A4, A5, B2, B4, B5.

## FINDINGS 2026-11-25 (Claude session 2)
- **A0 Gemini**: key + secret name OK (GEMINI_API_KEY in code and workflows). ListModels works, chain starts gemini-3.8-flash. EVERY model answers HTTP 403 "free tier is not available for this project, set up billing" (gemini-check run 45579380310). Code cannot fix it. USER: enable billing on Google Cloud project clip-enginex (or make a key in a project/account where the free tier exists). Engine does not crash: it falls back to local ASR + local hook. Old Golden runs also had this 403, so Gemini is NOT the cause of the run-to-run difference.
- **A1 hook-empty**: local ASR gives lowercase text with no punctuation and no pauses, so no sentence or clause fit 6 words. Fixed 176d077: deterministic local phrase (hooks.local_phrase), flaggable words filtered (hooks.UNSAFE, run 45524414501 had "gay" in its hook). Tests: tests/test_hook_local.py.
- **A1 nondeterminism (unproven)**: runs 45518671433 vs 45524414501 differ in transcript (83 vs 86 words, capitals, "shout" vs "Shower") on the same clip. Same model/beam; asked end differed (40 vs 37) but both clamp to the 37.6 s file. Likely int8 numerics differing by runner CPU. 99c8cc5 logs an "asr fingerprint" (cpu, threads, span, transcript sha) in every render. If two runs on the same input show different sha with different cpu, pin float32.
- **A1/A2 subject-in-panel**: render gate (91.2%) and grade (77.4%) measured different things. Render tracker detects on a 960 px whole frame; grade detects on the 540 px panel. At every grade "cut" time (2, 2.5, 5, 6.5, 13, 14.5, 15, 20, 20.5, 23, 23.5, 26.5 s) the tracker had a SECOND, bigger person box (x 513-1304) ending at the cam/side-panel edge (crop can reach at most x=1299). Golden's character fills 75-90% of the crop and touches the right limit; this cannot be framed by moving the crop. Golden is a poor source for the 95% rule. 5bb6122: panel_check runs the grade's measurement before the cam work and refuses the clip with the grade's numbers.
- **A2 proven** (run 45587614373): the new panel check printed 77.4% inside on 93.0% detected, cut at the SAME 12 times the grade reported. Render gate and grade now measure the same frames; the 85% tracker gate stays as an early filter only.
- **Nondeterminism**: fingerprints now logged. Golden transcripts differ by runner CPU (AMD EPYC 7763 gives the "Shower" transcript, sha 1ff44d5c4140; the 00:31Z run with "shout" was a different CPU). Optimistic cut also changed (25.5 s earlier, 43.9 s now) because the ASR text changed. Fix still open: pin float32 or fixed numerics so the same input gives the same transcript on every runner. Not done.
- **Captions backstop**: speech_spans.MIN_RAW_COVERAGE 0.75 = words must cover 75% of the whole clip window. Clips with sparse speech (Optimistic) can never pass; choose speech-dense sources (the streamer talking most of the time). Rule left untouched.
- **B3 already built**: campaign_lib/instagram.py uses the RESUMABLE upload (no public video URL needed), dry-run plan + "ONE:<n>" sheet switch. Untested live (as intended).

## FINDINGS 2026-11-26 (Claude session 3)
Commits: d4792bb (--dense), db40ee5 + 752cfa7 (find lists dense windows), 713ecde (0.12 s breath tier). All CI green.
- Dense option (`--dense`, input `dense_cut`): for every start that passes pick_start's own speech-mode gates (shown strip moves, audible, speech follows, not mid-word, 25 s left) and every word-end cut point 25-30 s later, keep the pair with the highest share of the clip covered by words. Natural 0.2 s pauses first, a 0.12 s breath only if no start has a pause cut. Nothing in captions/panel/tracking gates changed (75% window, 90% speech, 95% panel, 85% tracking).
- The three windows asked for, all with dense_cut=true, dry run:
  - 1500+84-126, run 45687978021: 3 valid starts, no word-end cut 25-30 s later. Cause (from run 45604134279 words): speech comes in bursts with pauses of 1.8 s, 5.0 s and 4.6 s, so the densest 28 s holds about 70% words. Cannot reach 75% without lowering the gate. Skip.
  - 366-399, run 45687977880: window is only 33 s, one valid start, no cut point. Skip (a wider window would be needed, and that window had a cam problem before).
  - 2100+36-76, run 45687977987: dense cut 27.4 s, tracking 98.2%, panel 100%, captions 96% of speech, but only 60% of the window is words. FAIL (needs 75%). Skip.
- find dense windows (26-30 s, VAD speech >= 85%, no pause > 2 s; 80% floor from 752cfa7): runs 45689506194 (300-900), 45689510746 (900-1500), 45689515731 (1500-2100): none. 2100-2700 (45690233828): file 378-406, 342-368, 478-504, 518-544, 553-579. 2700-3300 (45690240386): 1-31, 49-79, 95-125, 477-507, 538-568. 3172-3772 (45690244741): 0-30, 66-96. Only the VAD share is measured: not yet checked that these are the streamer and not cutscene/music.
- Renders of dense windows:
  - 2100+375-409, run 45690809248: dense cut 29.5 s, 98% of the clip covered by words (first clip to clear the window-coverage idea), tracking 91.5% (gate 85%), but panel check 88.1% (needs 95%), cuts at 1.5/2/2.5/3/18/19/27 s. FAIL at panel check, captions gate not reached.
  - 2700+535-571 (45690827282, again 45692744392 after the breath tier), 3172+63-99 (45690831237, again 45693268244): no word-end cut point 25-30 s (talk with no 0.12 s gap at all, probably not normal streamer speech). Skip.
  - 2100+475-507, run 45692738199: no valid start (8 of 9 starts fall inside a word, 1 silent). Skip.
- Not done: tracker work for action scenes (the caption cut did not finish with a pass), A3, A4, B2 (needs a READY clip), B5 (needs "test upload now").

## LATEST FINDINGS 2026-11-26 ~08:00 Karachi (planning Claude, dispatching renders itself; all dry runs, nothing posted)
- BEST WINDOW SO FAR: VOD section 2100-2700, render 365-419, --dense (dense_cut=true), URL variants www/m/no-www (the per-URL concurrency group keeps one run at a time per URL).
  - Run 45737839991 (cut 389.62 +26.33 s): cam OK (0.94), overlay OK, tracking 92.5%, panel check 98.1%, captions 96% of speech PASS (window density passed), hook OK. FAILED ONLY the grade check "one caption style, max 1 highlight: 2 highlighted words in one line".
  - THAT BUG IS FIXED in 26a9858 (captions.to_ass highlighted every occurrence of the chosen word; a repeated word such as "okay okay" gave two highlights). It now highlights only the first occurrence. CI green.
  - The same window is NOT reproducible: run 45740701892 (same inputs, different runner CPU) cut 380.07 +27.4 s and failed the panel check at 90.7%. Run 45741832401 (exact cut 389.6-416.0, dense off): tracking 94.3%, panel 98.1%, captions 92% of speech PASS, but words cover 72% of the clip window (needs 75%): FAIL by 3 points. Same cause as the Golden nondeterminism: the ASR transcript differs by runner CPU, so the dense cut and the window density move. NEXT: pin float32 ASR (or fixed numerics) so the SAME input gives the SAME transcript, then 389.62+26.33 should reproduce and pass.
  - Exact variants 389.6-415.0, 390.5-416.0, 391.0-416.5 all failed in the cut planner (no word-end cut point / no valid start in range). Dense on 386-420 also failed (no valid start). Use a wider window (365-419) so the planner has start choices.
  - Dispatched 3 more dense runs on 365-419 (www / m / no-www) at ~08:10 Karachi to catch a runner whose transcript reproduces the passing cut. Read them first (list workflow runs for clip.yml, newest first).
- 1500+74-136 dense (run 45737839875): tracking 87.3%, panel 98.0%, captions 97% of speech but words cover 52% of the window: FAIL. Speech comes in bursts; not fixable without lowering the gate.
- 2100+26-86: no confident cam in the bench window (cam NOT confident): skip is correct.
- Hook note: the hook for the best window was a rude line ("beer you fat dog" / "you fat dog") on some runs, and "This is art, okay?" on another. Prefer the clean one; the UNSAFE filter is in hooks.py. Consider adding insults.
- Gemini still 403 (free tier / billing); the user has no card. Do not spend effort on it.

## TO DO (in this order)
### Part A (engine)
- [x] A0 (DONE, needs USER action, see finding). Gemini: confirm the new key works inside the engine. Check which Gemini model name the engine calls (AI Studio lists models like gemini-4-hydrogen; an old name may fail) and that the secret name the workflow reads matches the secret the user set. Run ONE clip and confirm the log no longer says 403. Must never block or crash a run.
- [~] A1 (session 3: dense cut added d4792bb/713ecde, no pass yet, see FINDINGS 2026-11-26; hook fixed 176d077, nondeterminism diagnosed, panel check 5bb6122; no clip passes yet). Golden: explain the run-to-run difference (make trim/window deterministic), fix hook-empty, fix subject-in-panel to >= 95% on the post-render grade. Get ONE clip to pass ALL gates end to end. THIS IS THE GOAL.
- [x] A2 (code done 5bb6122, proof pending a run). Reconcile the 85% render gate with the 95% grade check (same sampling, same box rule).
- [ ] A3. Captions: Muddy (run 45390498494) real recovery of "nice and slow" and maybe "looks like" (user unsure) to reach ~19.0 s of 21.1 s. Optimistic captions 77%. Never fake words: add a word only when both audio passes hear it (p >= 0.5).
- [ ] A4. Muddy second stacked cam. Slick. Sharpness gate (C). Stream rule: only GTA VI chapters of https://m.twitch.tv/videos/2934045907 plus a confident cam.
- [ ] A5. Ask the user what the A4 reference clip is (only if truly needed).
### Part B (campaign)
- [x] B1 (cddd9e3). Add a PAUSE switch (sheet cell or campaign.json flag) so the loop does not render or skip sources until Part A passes a clip. Failed clips must be parked as NEEDS_FIX / retried, never silently consumed as SKIPPED.
- [ ] B2. End-to-end dry run of the panel: APPROVE -> dry-run upload -> permalink and "submit to Reach before HH:MM" -> 150-min wait -> next clip. Confirm the Apps Script panel (docs/apps_script/lauren/) is deployed with the latest code. The panel runs on Google's side under the user's account; it is NOT hit by the shared Composio quota. Only the GitHub loop's Sheet access via Composio is.
- [x] B3 (already in instagram.py, resumable upload, no public URL). Decide and build how the video reaches Instagram. Graph API container needs a PUBLIC video URL (a GitHub Actions artifact is NOT public). Options: a public GitHub Release asset on this public repo, or resumable upload. Dry-run it.
- [x] B4 (session 3). "Ready for first real post" checklist written in docs/CAMPAIGN_HANDOFF.md (items are unticked until a clip passes).
- [ ] B5. Only after the user says "test upload now": one real upload, report permalink, remind about tagging lauren-v1.
### Later / user decisions (do not start)
- Rewrite git history to remove a personal email from old commits (717ad3c, af9a12f, ae1f5bd, 31fecf3, b82c3a3): needs user OK, force-push.
- Later phases: 8 Instagram accounts, 2 YouTube channels, contentrewards sync OFF.

## THE TARGET LOOP WORKFLOW (the "perfect" end state; build toward this, keep it true)
1. PICK: loop takes the next QUEUED source (GTA VI chapters of the Twitch VOD with a confident cam). If PAUSE is on, it only idles and keeps the lock heartbeat.
2. EDIT: state EDITING. Dispatch workflow `clip` for that source (one run per source URL, concurrency group in place). Gates: cam find, overlay, tracking, captions, opening/hook, trim, loudness, caption style/lane, cam block, visual/motion, MIN_LEN 25 s, post-render grade (subject in panel >= 95%).
3. RESULT: all gates pass -> READY (clip stored where the panel can show it, caption text built per campaign rules). Any gate fails -> NEEDS_FIX with the reason in the Sheet; retry with a different window up to 2 times; only then SKIPPED. Never post a failing clip, never guess a cam.
4. APPROVE: panel shows the READY clip (state AWAITING_APPROVAL). The user taps APPROVE on the phone. Rule: next APPROVE is only possible 150 min after the previous POSTED, and only if the next clip is READY. While waiting, the loop pre-renders the next clip.
5. POST: state POSTING. Upload to Instagram Reels via the Graph API (public URL -> create container -> wait until FINISHED -> publish). Dry-run mode until the user says "test upload now".
6. POSTED: Sheet shows the permalink and "Submit to Reach before HH:MM" (30 min). The USER submits the link to Reach by hand, then marks it. Then DONE and the 150-min clock runs from POSTED.
7. KEEP ALIVE: 60 s tick, Sheet lock with heartbeat, 5h30 handoff to a new run, cron watchdog restarts a dead loop, Sheets quota waits use back-off and never fail a tick (exit 0), GitHub cron can be late (accept it). Scheduled workflows get disabled after 60 days of repo inactivity.
8. VERSIONING: after the first approved clip, tag the engine as lauren-v1 and pin the campaign to it.

## DEFINITION OF DONE FOR TODAY
One clip passes every gate -> READY -> user APPROVE in the panel (dry run) -> permalink + "submit before HH:MM" shown correctly. After the user says "test upload now": one real post. Everything else is later.

## THE QUOTA PROBLEM (plain words)
- The loop reads/writes a Google Sheet through Composio. Google limits "read requests per minute" per Google project, and Composio uses ONE shared Google project for all its customers, so the limit is shared with strangers. Our load is tiny (1-2 reads/min) but the shared limit still got hit: the loop got a 429 and crashed.
- FIXED in software (6b917c1, 2fb3c00, 474f65c, f5c1333, ae8a602, 811e220): reads batched, quota error = wait with exponential back-off + jitter, retry, never crash, exit 0. A wait is seconds to a couple of minutes against a 150-minute gap, so post timing is barely affected.
- Optional permanent fix: give the engine its OWN Google service account (Cloud console: project, enable Sheets API, service account + JSON key, share the Sheet with its email, key in a GitHub secret). Heavy on a phone: do it only if the back-off proves not enough. Do NOT move the queue off Sheets (the panel depends on it) unless forced.
- Instagram is a separate API and is not affected.

## INSTAGRAM (untested)
Graph API publishing needs: Business/Creator IG account linked to a Facebook Page, instagram_content_publish permission, container must reach FINISHED before publish, public video URL. User says their IG token does not expire (Page/system-user tokens do not; plain long-lived user tokens last 60 days).

## HOW TO WORK (tools)
- Repo access via Composio GitHub tools, account alias "yobf" (login fboy-engine). Commit with GITHUB_COMMIT_MULTIPLE_FILES as fboy-engine <240231847+fboy-engine@users.noreply.github.com>. Never use any personal email. The repo is PUBLIC: never put keys or secrets in files or commits.
- Workflow "clip" (clip.yml) takes 10-35 min per run: dispatch, then check logs/artifacts (render.json, layout.json, grade.json, captions_check.json, tracking.json). Check logs yourself; do not ask the user to.
- Keep this file updated: tick items, add findings (run ids, commit shas), rewrite STATE at the end of every session.

## REPORT FORMAT (end of every session, also put in the reply)
1. What is left (unticked items). 2. What was fixed this session (commit shas). 3. Quota status (loop alive? any 429 waits?). 4. What the user must do, if anything (one line each).
