/**
 * Clip review page (Apps Script web app). Drive folder "ClipPool" = clips waiting for your decision.
 * Rounds: clips come into the page only when the timer is open (150 min after the last post).
 * Approve (one per round) -> wait for the link -> Copy link -> the clip is trashed. Delete = trash (also for new clips that wait for the timer). New passing clips are copied in from the GitHub release "pool" (public, no secrets).
 */
var SHEET_ID = '1VYtK6mm40NXyB6ixLRoMtsc5yDxFXX9u_FUCcLGLvh8';
var POOL_NAME = 'Lauren';
var POOL_OLD = ['Lauren Hamden', 'ClipPool'];                // earlier names of this same folder
var CAMP = 'Campaign', REVIEW = 'Review';
var ROW_APPROVE = 7, ROW_LINK = 10, ROW_UNLOCK = 16;
var GAP_MS = 150 * 60000;
var REPO = 'fboy-engine/clip-engine';
var LINK_RE = /^https:\/\/(www\.)?instagram\.com\/\S+$/i;
var CH = 3 * 1024 * 1024;

function doGet() {
  return HtmlService.createHtmlOutputFromFile('Index').setTitle('Clips')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1, viewport-fit=cover');
}
function named_(name) {                                   // every live Drive folder with exactly this name
  var out = [], it = DriveApp.getFoldersByName(name);
  while (it.hasNext()) out.push(it.next());
  return out;
}
function pool_() {
  var now = named_(POOL_NAME);
  if (now.length === 1) return now[0];
  if (now.length > 1) throw new Error('Stopped: ' + now.length + ' Drive folders are named "' + POOL_NAME + '". Nothing was renamed. Ask before continuing.');
  var old = [];                                           // an earlier name: renamed once, in place, the clips stay in it
  POOL_OLD.forEach(function (n) { old = old.concat(named_(n)); });
  if (old.length > 1) throw new Error('Stopped: ' + old.length + ' Drive folders carry an earlier pool name. Nothing was renamed. Ask before continuing.');
  if (old.length === 1) { old[0].setName(POOL_NAME); return old[0]; }
  return DriveApp.createFolder(POOL_NAME);
}
function props_() { return PropertiesService.getScriptProperties(); }
function camp_() { return SpreadsheetApp.openById(SHEET_ID).getSheetByName(CAMP); }
function cell_(row) { return camp_().getRange(row, 2).getValue(); }
function num_(k) { return Number(props_().getProperty(k) || 0); }
function inPool_(id) {
  var f = DriveApp.getFileById(id), ps = f.getParents(), pid = pool_().getId();
  while (ps.hasNext()) if (ps.next().getId() === pid) return f;
  throw new Error('Not a pool clip');
}
function videos_() {
  var out = [], it = pool_().getFiles();
  while (it.hasNext()) { var f = it.next(); if (String(f.getMimeType()).indexOf('video/') === 0 && !/\.pv\.mp4$/i.test(f.getName())) out.push(f); }
  return out;
}
function pvMap_() {                                       // small preview copies (name.pv.mp4): what the page plays, so a slow connection loads fast
  var m = {}, it = pool_().getFiles();
  while (it.hasNext()) { var f = it.next(), n = f.getName(); if (/\.pv\.mp4$/i.test(n)) m[n.replace(/\.pv\.mp4$/i, '')] = f.getId(); }
  return m;
}
function trashPv_(f) {
  var it = pool_().getFilesByName(f.getName().replace(/\.[^.]+$/, '') + '.pv.mp4');
  while (it.hasNext()) it.next().setTrashed(true);
}
function lastPostMs_() {                                  // real post time: newest POSTED row's column E (written by the engine)
  var sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(REVIEW), best = 0;
  if (!sh) return 0;
  var v = sh.getDataRange().getValues();
  for (var i = 1; i < v.length; i++) {
    var t = Date.parse(String(v[i][4] || ''));
    if (String(v[i][2]) === 'POSTED' && !isNaN(t) && t > best) best = t;
  }
  return best;
}
function unlockMs_() {
  var s = Date.parse(String(cell_(ROW_UNLOCK))), lp = lastPostMs_();
  return Math.max(lp ? lp + GAP_MS : 0, isNaN(s) ? 0 : s);
}
function heldTs_(d) { var m = /^held:(\d+)$/.exec(d); return m ? Number(m[1]) : (d === 'held' ? 1 : -1); }

function markReview_(id, name, state, link) {
  var ss = SpreadsheetApp.openById(SHEET_ID), sh = ss.getSheetByName(REVIEW);
  if (!sh) { sh = ss.insertSheet(REVIEW); sh.appendRow(['file_id', 'name', 'state', 'link']); }
  var v = sh.getDataRange().getValues();
  for (var i = 1; i < v.length; i++) if (v[i][0] === id) { sh.getRange(i + 1, 3, 1, 2).setValues([[state, link || '']]); return; }
  sh.appendRow([id, name || '', state, link || '']);
}
function reviewRow_(id) {
  var sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(REVIEW);
  if (!sh) return null;
  var v = sh.getDataRange().getValues();
  for (var i = v.length - 1; i >= 1; i--) if (v[i][0] === id) return {state: String(v[i][2]), link: String(v[i][3] || '').trim(), time: Date.parse(String(v[i][4] || ''))};
  return null;
}
function withLock_(fn) {
  var l = LockService.getScriptLock();
  if (!l.tryLock(20000)) return {ok: false, message: 'Busy, try again.'};
  try { return fn(); } finally { l.releaseLock(); }
}

/** Pool listing: GitHub's API first; if it refuses (shared Google addresses hit its limit), the plain download file pool-index.json. */
function listAssets_(log) {
  var r = UrlFetchApp.fetch('https://api.github.com/repos/' + REPO + '/releases/tags/pool', {muteHttpExceptions: true, headers: {Accept: 'application/vnd.github+json'}});
  log.api = r.getResponseCode();
  if (log.api === 200) return JSON.parse(r.getContentText()).assets || [];
  var m = UrlFetchApp.fetch('https://github.com/' + REPO + '/releases/download/pool/pool-index.json', {muteHttpExceptions: true, followRedirects: true});
  log.index = m.getResponseCode();
  return m.getResponseCode() === 200 ? JSON.parse(m.getContentText()) : null;
}

/** Copy new passing clips from the GitHub release "pool" into the pool folder. Runs from the page and from a timer (installSync). Progress is saved after every file and every error is kept (see syncStatus). */
function syncPool() {
  return withLock_(function () {
    var p = props_(), n = 0, log = {t: new Date().toISOString(), added: 0, errors: []};
    try {
      var assets = listAssets_(log);
      if (!assets) log.err = 'could not list the pool';
      else {
        assets.sort(function (a, b) { return a.created_at < b.created_at ? -1 : 1; });
        var done = JSON.parse(p.getProperty('IMPORTED') || '[]'), t0 = Date.now();
        for (var i = 0; i < assets.length && n < 40 && Date.now() - t0 < 200000; i++) {
          var a = assets[i];
          if (done.indexOf(a.id) >= 0 || !/\.mp4$/i.test(a.name)) continue;
          try {
            var res = UrlFetchApp.fetch(a.browser_download_url, {muteHttpExceptions: true});
            if (res.getResponseCode() !== 200) { log.errors.push(a.name + ' http ' + res.getResponseCode()); continue; }
            if (/\.pv\.mp4$/i.test(a.name)) { var old = pool_().getFilesByName(a.name); while (old.hasNext()) old.next().setTrashed(true); }   // a remade preview replaces the earlier one
            pool_().createFile(res.getBlob().setName(a.name).setContentType('video/mp4'));
            done.push(a.id); n++;
            p.setProperty('IMPORTED', JSON.stringify(done.slice(-400)));
          } catch (e) { log.errors.push(a.name + ': ' + e); }
        }
      }
    } catch (e) { log.err = String(e); }
    log.added = n; log.errors = log.errors.slice(0, 5);
    p.setProperty('SYNC_LAST', JSON.stringify(log));
    return {ok: true, added: n};
  });
}
function syncStatus() { return props_().getProperty('SYNC_LAST') || 'never ran'; }
/** Run once: makes syncPool run by itself every 5 minutes, even when the page is closed. */
function installSync() {
  var ts = ScriptApp.getProjectTriggers();
  for (var i = 0; i < ts.length; i++) if (ts[i].getHandlerFunction() === 'syncPool') return 'already installed';
  ScriptApp.newTrigger('syncPool').timeBased().everyMinutes(5).create();
  return 'installed';
}

function getState() {
  var p = props_(), now = Date.now(), appr = p.getProperty('APPROVED_ID');
  if (appr) {
    var rv = reviewRow_(appr);
    if (rv && rv.state === 'POSTED' && LINK_RE.test(rv.link)) {                // the engine posted it: the link is in the Review tab
      try { var af = DriveApp.getFileById(appr); trashPv_(af); af.setTrashed(true); } catch (e) {}
      p.setProperty('LAST_LINK', rv.link); p.deleteProperty('APPROVED_ID');
      var pt = (rv.time && !isNaN(rv.time)) ? rv.time : now;
      p.setProperty('LAST_POST', String(pt)); p.setProperty('NEXT_OK', String(pt + GAP_MS));
      appr = null;
    } else if ((rv && rv.state === 'FAILED') || (num_('APPROVED_AT') && now - num_('APPROVED_AT') > 25 * 60000)) {                                 // refused: the clip goes back to the list
      try { DriveApp.getFileById(appr).setDescription('shown'); } catch (e) {}
      p.deleteProperty('APPROVED_ID'); appr = null;
    }
  }
  var unlock = unlockMs_(), open = now >= unlock;
  var last = p.getProperty('LAST_LINK');
  if (last) return {phase: 'link', link: last, clips: [], now: now, unlock: unlock};
  if (appr) return {phase: 'waiting', clips: [], now: now, unlock: unlock};
  var files = videos_(), shown = [], hidden = 0, fresh = [], lastPost = num_('LAST_POST'), pvm = pvMap_();
  var anyShown = files.some(function (f) { return f.getDescription() === 'shown'; });
  if (!(open && !anyShown) && (open || anyShown)) {     // a round is on: clips that just arrived join it right away
    files.forEach(function (f) { if ((f.getDescription() || '') === '') f.setDescription('shown'); });
  }
  if (open && !anyShown) {   // new round: bring in new + kept clips
    files.forEach(function (f) {
      var d = f.getDescription() || '', h = heldTs_(d);
      if (d === '' || h >= 0) f.setDescription('shown');   // timer is up: new clips and every kept clip come back
    });
  }
  files.forEach(function (f) {
    var d = f.getDescription() || '';
    if (d === 'shown') shown.push({id: f.getId(), name: f.getName().replace(/\.[^.]+$/, ''), ts: f.getDateCreated().getTime()});
    else if (d === '') fresh.push({id: f.getId(), name: f.getName().replace(/\.[^.]+$/, ''), ts: f.getDateCreated().getTime()});
    else if (heldTs_(d) >= 0) hidden++;
  });
  fresh.sort(function (a, b) { return b.ts - a.ts; });
  shown.sort(function (a, b) { return b.ts - a.ts; });
  return {phase: shown.length ? 'list' : 'idle', clips: shown.map(function (c) { return {id: c.id, name: c.name, pv: pvm[c.name] || ''}; }),
          open: open, unlock: unlock, now: now, saved: hidden,
          preview: (shown.length || open) ? [] : fresh.map(function (c) { return {id: c.id, name: c.name, pv: pvm[c.name] || ''}; })};   // new clips: watch only until the timer ends
}

function decide(id, action) {
  return withLock_(function () {
    var p = props_(), st = getState();
    if (action !== 'delete' && st.phase !== 'list') return {ok: false, message: 'Nothing to decide right now.', state: st};
    var f = inPool_(id), d = f.getDescription();
    if (action === 'delete') {                          // works on listed clips and on new clips that are still waiting for the timer
      if (d === 'approved') return {ok: false, message: 'That clip is being posted.', state: st};
      trashPv_(f); f.setTrashed(true);
    } else if (d !== 'shown') return {ok: false, message: 'That clip already has a decision.', state: getState()};
    else if (action === 'approve') {
      if (!st.open) return {ok: false, message: 'Approve is not open yet.', state: st};
      p.setProperty('APPROVED_ID', id); p.setProperty('APPROVED_AT', String(Date.now()));
      f.setDescription('approved');
      markReview_(id, f.getName(), 'APPROVED', '');
      SpreadsheetApp.flush();
    } else return {ok: false, message: 'Unknown action', state: st};
    return {ok: true, state: getState()};
  });
}

function cancelWait() {
  var p = props_(), id = p.getProperty('APPROVED_ID');
  if (id) { try { DriveApp.getFileById(id).setDescription('shown'); } catch (e) {} p.deleteProperty('APPROVED_ID'); }
  return getState();
}

function dismissLink() { props_().deleteProperty('LAST_LINK'); return getState(); }

function clipInfo(id) { return {size: inPool_(id).getSize(), ch: CH}; }
function clipChunk(id, start, end) {
  inPool_(id);
  if (end - start >= CH) throw new Error('range too big');
  var r = UrlFetchApp.fetch('https://www.googleapis.com/drive/v3/files/' + encodeURIComponent(id) + '?alt=media', {
    headers: {Authorization: 'Bearer ' + ScriptApp.getOAuthToken(), Range: 'bytes=' + start + '-' + end}, muteHttpExceptions: true});
  if (r.getResponseCode() >= 300) throw new Error('read failed ' + r.getResponseCode());
  return Utilities.base64Encode(r.getContent());
}
