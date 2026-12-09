# Clip review page (lauren2)

Replaces docs/apps_script/lauren (Code.gs, Index.html, appsscript.json). Same project, same /exec URL: paste the three files over the old ones, Save, then Deploy > Manage deployments > pencil > New version (keep the same deployment). Authorize Drive when asked.

Raw links:
- https://raw.githubusercontent.com/fboy-engine/clip-engine/main/docs/apps_script/lauren2/Code.gs
- https://raw.githubusercontent.com/fboy-engine/clip-engine/main/docs/apps_script/lauren2/Index.html
- https://raw.githubusercontent.com/fboy-engine/clip-engine/main/docs/apps_script/lauren2/appsscript.json

How it works: the Drive folder `ClipPool` (created on first open) holds the clips waiting. Each clip plays on the page. Approve (tap twice) hides the rest and ticks Campaign!B7, adds a row in the `Review` tab (file id, name, APPROVED), shows "Wait for the link...", then Copy link when Campaign!B10 gets a new instagram link; the file is then deleted from Drive. Keep marks the file "saved" (stays in the list next round). Delete (tap twice) trashes it.

NOT wired yet (engine side): (1) the engine must save every PASSING clip into ClipPool (Drive); (2) on APPROVED it must upload the file whose id is in the Review tab and write the permalink to Campaign!B10. Until then the page shows whatever mp4 you drop in ClipPool.

## Oxillery tab (added; Lauren behaves as before)

To update the live page: in the same Apps Script project, add a script file named `Ox` and paste Ox.gs into it, paste the new Index.html over the old one, Save, then Deploy > Manage deployments > pencil > New version. Code.gs also changed once (the Lauren Drive folder is now named `Lauren`, renamed in place from `Lauren Hamden` or `ClipPool`; if two folders match it stops and asks), so paste Code.gs too. appsscript.json is unchanged.

- https://raw.githubusercontent.com/fboy-engine/clip-engine/main/docs/apps_script/lauren2/Ox.gs
- https://raw.githubusercontent.com/fboy-engine/clip-engine/main/docs/apps_script/lauren2/Index.html

Use: switch to Oxillery, pick a ready account, tap Approve on a clip twice. The `ox-post` workflow posts it and writes the link back. Each account: 2 hours between posts, 3 per 24 hours. Any Instagram error stops all Oxillery posting until you press "I checked". A posted clip is never offered again.
Instagram's API cannot pin comments: the poster adds the caption as a comment and you pin it in the app.

### Oxillery Drive folder (own folder, separate from Lauren's)

Ox.gs keeps a private Drive folder named `Oxillery` (created on first use; if two folders share the name it stops and asks). It holds, for every clip that is waiting, the preview (`ox-*.pv.mp4`), the frames sheet (`ox-*.jpg`) and the clip (`ox-*.mp4`), copied from the GitHub release `oxillery-pool`. The page plays previews and shows frames from this folder; a file not there yet is fetched once from the release and kept. Once a clip's row says POSTED its Drive copies are trashed. Nothing here touches the Lauren folder, the Lauren sheet cells or Index.html.

- Run `installOxSync` once (Run button, pick the function) so the folder fills by itself every 5 minutes. `oxSyncStatus` shows the last run.
- The release `oxillery-pool` stays PUBLIC because the poster needs a link Instagram can read. Public files: `ox-*.mp4`, `ox-*.pv.mp4`, `ox-*.jpg`, `index.json`, for every clip in the pool.
- Check after pasting (this needs you, Apps Script cannot be opened from here): open the Lauren tab, tap a card, play a preview, approve a test clip; only then open Oxillery.
