/** Oxillery tab of the review page. Separate from the Lauren code in Code.gs. Nothing here posts: Approve only writes
 *  a row in the "Oxillery" sheet tab; the ox-post workflow posts approved rows and re-checks every rule itself. */
var OX_TAB = 'Oxillery';
var OX_ACCOUNTS = ['oxillery.clip', 'oxillery.cilp', 'oxillery.cilps', 'oxillery.clix', 'oxillery.clixs'];
var OX_GAP = 2 * 3600000;                                    // the only limit: 2 hours between posts on one account
var OX_RESET = Date.parse('2026-12-09T17:20:00Z');          // posts before this moment no longer count toward the timer
var OX_POOL = 'https://github.com/' + REPO + '/releases/download/oxillery-pool/';
var OX_FOLDER = 'Oxillery';                                   // private Drive folder with the preview, frames and copy of each clip
var OX_STOP = ['FAILED', 'UNCERTAIN', 'POSTED_ERROR'];
var OX_USED = ['APPROVED', 'POSTING', 'POSTED', 'UNCERTAIN', 'POSTED_ERROR', 'SEEN_UNCERTAIN', 'DELETED'];

function oxSheet_() {
  var ss = SpreadsheetApp.openById(SHEET_ID), sh = ss.getSheetByName(OX_TAB);
  if (!sh) {
    sh = ss.insertSheet(OX_TAB);
    sh.appendRow(['clip', 'account', 'state', 'link', 'approved_utc', 'posted_utc', 'note', 'submitted']);
    sh.getRange('A:H').setNumberFormat('@');
  }
  return sh;
}
function oxRows_() {
  return oxSheet_().getDataRange().getValues().slice(1).map(function (r, i) {
    return {n: i + 2, clip: String(r[0]), account: String(r[1]), state: String(r[2]), link: String(r[3]),
            approved: Date.parse(String(r[4])) || 0, posted: Date.parse(String(r[5])) || 0, note: String(r[6]), submitted: String(r[7])};
  });
}
function oxPool_() {                                          // GitHub sometimes does not answer for a moment: retry, then fall back to the last good list
  var cache = CacheService.getScriptCache(), last = null;
  for (var i = 0; i < 3; i++) {
    try {
      var r = UrlFetchApp.fetch(OX_POOL + 'index.json', {muteHttpExceptions: true, followRedirects: true});
      if (r.getResponseCode() === 200) {
        var t = r.getContentText();
        try { cache.put('OX_POOL_LAST', t, 21600); } catch (e) {}
        return JSON.parse(t);
      }
    } catch (e) { last = e; }
    Utilities.sleep(800);
  }
  var c = cache.get('OX_POOL_LAST');
  if (c) return JSON.parse(c);
  throw last || new Error('The clip list is not reachable right now.');
}
function oxAccount_(name, rows, now) {
  var mine = rows.filter(function (r) { return r.account === name && OX_USED.indexOf(r.state) >= 0; });
  var times = mine.map(function (r) { return Math.min(r.posted || r.approved || now, now); })
    .filter(function (t) { return t >= OX_RESET; }).sort(function (a, b) { return b - a; });
  var free = times.length ? times[0] + OX_GAP : 0;
  var today = times.filter(function (t) { return now - t < 86400000; });
  return {name: name, free: free, today: today.length, busy: mine.some(function (r) { return r.state === 'APPROVED' || r.state === 'POSTING'; })};
}
function oxState() {
  var rows = oxRows_(), now = Date.now();
  var used = {};
  rows.forEach(function (r) { if (OX_USED.indexOf(r.state) >= 0) used[r.clip] = 1; });
  var stop = rows.filter(function (r) { return OX_STOP.indexOf(r.state) >= 0; })[0] || null;
  return {
    now: now,
    accounts: OX_ACCOUNTS.map(function (a) { return oxAccount_(a, rows, now); }),
    clips: oxPool_().filter(function (c) { return !used[c.name]; }),
    stop: stop && {account: stop.account, clip: stop.clip, state: stop.state, note: stop.note, link: stop.link},
    recent: rows.filter(function (r) { return r.state !== 'DELETED'; }).slice(-8).reverse().map(function (r) {
      return {clip: r.clip, account: r.account, state: r.state, link: r.link, posted: r.posted, note: r.note, n: r.n, submitted: !!r.submitted};
    })
  };
}
function oxApprove(clip, account) {
  return withLock_(function () {
    var st = oxState();
    if (st.stop) return {ok: false, message: 'Posting is stopped. Check the error first.', state: st};
    var acc = st.accounts.filter(function (a) { return a.name === account; })[0];
    if (!acc || acc.busy || acc.free > st.now) return {ok: false, message: 'That account is not available yet.', state: st};
    if (!st.clips.some(function (c) { return c.name === clip; })) return {ok: false, message: 'That clip is already used.', state: st};
    oxSheet_().appendRow([clip, account, 'APPROVED', '', new Date().toISOString(), '', '', '']);
    SpreadsheetApp.flush();
    return {ok: true, state: oxState()};
  });
}
/** "I checked": lets posting continue. An uncertain clip stays used forever; a failed one returns to the list. */
function oxClear() {
  return withLock_(function () {
    var sh = oxSheet_();
    oxRows_().forEach(function (r) {
      if (r.state === 'FAILED') sh.getRange(r.n, 3).setValue('SEEN_FAILED');
      if (r.state === 'UNCERTAIN' || r.state === 'POSTED_ERROR') sh.getRange(r.n, 3).setValue('SEEN_UNCERTAIN');
    });
    return {ok: true, state: oxState()};
  });
}
/** Delete button: trashes the clip's files (clip, preview, frames) in the Oxillery Drive folder and marks the clip as used,
 *  so it never comes back. Refused while the clip is being posted or was already posted. */
function oxDelete(clip) {
  return withLock_(function () {
    if (!/^ox-[A-Za-z0-9_-]+\.mp4$/.test(clip)) return {ok: false, message: 'Bad clip name.', state: oxState()};
    var rows = oxRows_();
    if (rows.some(function (r) { return r.clip === clip && OX_USED.indexOf(r.state) >= 0 && r.state !== 'DELETED'; }))
      return {ok: false, message: 'That clip is being posted or was already posted.', state: oxState()};
    var fo = oxFolder_(), st = oxStem_(clip);
    ['.mp4', '.pv.mp4', '.jpg'].forEach(function (x) { var it = fo.getFilesByName(st + x); while (it.hasNext()) it.next().setTrashed(true); });
    oxSheet_().appendRow([clip, '', 'DELETED', '', new Date().toISOString(), '', 'deleted from the page', '']);
    SpreadsheetApp.flush();
    return {ok: true, state: oxState()};
  });
}
function oxSubmitted(n) { oxSheet_().getRange(Number(n), 8).setValue('yes'); return oxState(); }
/** The Oxillery Drive folder: found by name; if two share the name nothing is guessed, it stops; if none, one is created. */
function oxFolder_() {
  var now = named_(OX_FOLDER);
  if (now.length === 1) return now[0];
  if (now.length > 1) throw new Error('Stopped: ' + now.length + ' Drive folders are named "' + OX_FOLDER + '". Ask before continuing.');
  return DriveApp.createFolder(OX_FOLDER);
}
function oxMime_(name) { return /\.jpg$/i.test(name) ? 'image/jpeg' : 'video/mp4'; }
function oxStem_(name) { return String(name).replace(/\.pv\.mp4$/i, '').replace(/\.(mp4|jpg)$/i, ''); }
function oxSave_(fo, name, bytes) {                           // replaces an older file of the same name (a remade preview)
  var old = fo.getFilesByName(name);
  while (old.hasNext()) old.next().setTrashed(true);
  fo.createFile(Utilities.newBlob(bytes, oxMime_(name), name));
}
/** Preview video or frames sheet of one clip, as base64. Read from the Oxillery Drive folder; if it is not there yet it is
 *  fetched once from the GitHub release and kept in the folder. Only ox-*.pv.mp4 and ox-*.jpg can be asked for. */
function oxFile(name) {
  if (!/^ox-[A-Za-z0-9_-]+(\.pv\.mp4|\.jpg)$/.test(name)) throw new Error('bad name');
  var fo = oxFolder_(), it = fo.getFilesByName(name);
  if (it.hasNext()) return Utilities.base64Encode(it.next().getBlob().getBytes());
  var r = UrlFetchApp.fetch(OX_POOL + name, {followRedirects: true});
  var bytes = r.getContent();
  try { oxSave_(fo, name, bytes); } catch (e) {}              // a failed copy must not stop the page from showing the clip
  return Utilities.base64Encode(bytes);
}
function oxListAssets_(log) {
  var r = UrlFetchApp.fetch('https://api.github.com/repos/' + REPO + '/releases/tags/oxillery-pool', {muteHttpExceptions: true, headers: {Accept: 'application/vnd.github+json'}});
  log.api = r.getResponseCode();
  if (log.api === 200) return JSON.parse(r.getContentText()).assets || [];
  var out = [];                                               // fallback: the plain index.json (no asset ids; a file already in Drive is not refreshed)
  oxPool_().forEach(function (c) {
    var st = oxStem_(c.name);
    ['.pv.mp4', '.jpg', '.mp4'].forEach(function (x) { out.push({id: st + x, name: st + x, browser_download_url: OX_POOL + st + x}); });
  });
  return out;
}
/** Copies each new passing clip (preview and frames first, then the clip itself) from the release oxillery-pool into the
 *  Oxillery Drive folder, replaces files that were remade, and trashes the Drive copies of clips that are already posted.
 *  Never touches the release, the sheet tab or the Lauren folder. Progress is saved after every file. */
function oxSync() {
  return withLock_(function () {
    var p = props_(), n = 0, log = {t: new Date().toISOString(), added: 0, errors: []};
    try {
      var fo = oxFolder_(), rows = oxRows_(), used = {}, posted = {};
      rows.forEach(function (r) { if (OX_USED.indexOf(r.state) >= 0) used[oxStem_(r.clip)] = 1; if (r.state === 'POSTED' || r.state === 'DELETED') posted[oxStem_(r.clip)] = 1; });
      var all = fo.getFiles();
      while (all.hasNext()) { var f = all.next(); if (posted[oxStem_(f.getName())]) f.setTrashed(true); }
      var assets = oxListAssets_(log);
      var rank = function (a) { return /\.pv\.mp4$/i.test(a.name) ? 0 : /\.jpg$/i.test(a.name) ? 1 : 2; };
      assets = assets.filter(function (a) { return /^ox-[A-Za-z0-9_-]+(\.pv\.mp4|\.jpg|\.mp4)$/.test(a.name) && !used[oxStem_(a.name)]; });
      assets.sort(function (a, b) { return rank(a) - rank(b); });
      var done = JSON.parse(p.getProperty('OX_IMPORTED') || '{}'), t0 = Date.now();
      for (var i = 0; i < assets.length && n < 30 && Date.now() - t0 < 200000; i++) {
        var a = assets[i], have = fo.getFilesByName(a.name);
        if (done[a.name] === String(a.id) && have.hasNext()) continue;
        try {
          var res = UrlFetchApp.fetch(a.browser_download_url, {muteHttpExceptions: true, followRedirects: true});
          if (res.getResponseCode() !== 200) { log.errors.push(a.name + ' http ' + res.getResponseCode()); continue; }
          oxSave_(fo, a.name, res.getContent());
          done[a.name] = String(a.id); n++;
          p.setProperty('OX_IMPORTED', JSON.stringify(done));
        } catch (e) { log.errors.push(a.name + ': ' + e); }
      }
    } catch (e) { log.err = String(e); }
    log.added = n; log.errors = log.errors.slice(0, 5);
    p.setProperty('OX_SYNC_LAST', JSON.stringify(log));
    return {ok: true, added: n};
  });
}
function oxSyncStatus() { return props_().getProperty('OX_SYNC_LAST') || 'never ran'; }
/** Run once: makes oxSync run by itself every 5 minutes, even when the page is closed. */
function installOxSync() {
  var ts = ScriptApp.getProjectTriggers();
  for (var i = 0; i < ts.length; i++) if (ts[i].getHandlerFunction() === 'oxSync') return 'already installed';
  ScriptApp.newTrigger('oxSync').timeBased().everyMinutes(5).create();
  return 'installed';
}
