/** Oxillery tab of the review page. Separate from the Lauren code in Code.gs. Nothing here posts: Approve only writes
 *  a row in the "Oxillery" sheet tab; the ox-post workflow posts approved rows and re-checks every rule itself. */
var OX_TAB = 'Oxillery';
var OX_ACCOUNTS = ['oxillery.clip', 'oxillery.cilp', 'oxillery.cilps', 'oxillery.clix', 'oxillery.clixs'];
var OX_GAP = 2 * 3600000, OX_PER_DAY = 3;
var OX_POOL = 'https://github.com/' + REPO + '/releases/download/oxillery-pool/';
var OX_STOP = ['FAILED', 'UNCERTAIN', 'POSTED_ERROR'];
var OX_USED = ['APPROVED', 'POSTING', 'POSTED', 'UNCERTAIN', 'POSTED_ERROR', 'SEEN_UNCERTAIN'];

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
function oxPool_() {
  var r = UrlFetchApp.fetch(OX_POOL + 'index.json', {muteHttpExceptions: true, followRedirects: true});
  return r.getResponseCode() === 200 ? JSON.parse(r.getContentText()) : [];
}
function oxAccount_(name, rows, now) {
  var mine = rows.filter(function (r) { return r.account === name && OX_USED.indexOf(r.state) >= 0; });
  var times = mine.map(function (r) { return r.posted || r.approved || now; }).sort(function (a, b) { return b - a; });
  var today = times.filter(function (t) { return now - t < 86400000; });
  var free = times.length ? times[0] + OX_GAP : 0;
  if (today.length >= OX_PER_DAY) free = Math.max(free, today[OX_PER_DAY - 1] + 86400000);
  return {name: name, free: free, today: today.length, busy: mine.some(function (r) { return r.state === 'APPROVED' || r.state === 'POSTING'; })};
}
function oxState() {
  var rows = oxRows_(), now = Date.now();
  var used = {};
  rows.forEach(function (r) { if (OX_USED.indexOf(r.state) >= 0) used[r.clip] = 1; });
  var stop = rows.filter(function (r) { return OX_STOP.indexOf(r.state) >= 0; })[0] || null;
  return {
    now: now, perDay: OX_PER_DAY,
    accounts: OX_ACCOUNTS.map(function (a) { return oxAccount_(a, rows, now); }),
    clips: oxPool_().filter(function (c) { return !used[c.name]; }),
    stop: stop && {account: stop.account, clip: stop.clip, state: stop.state, note: stop.note, link: stop.link},
    recent: rows.slice(-8).reverse().map(function (r) {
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
function oxSubmitted(n) { oxSheet_().getRange(Number(n), 8).setValue('yes'); return oxState(); }
function oxFile(name) {
  if (!/^ox-[A-Za-z0-9_-]+(\.pv\.mp4|\.jpg)$/.test(name)) throw new Error('bad name');
  var r = UrlFetchApp.fetch(OX_POOL + name, {followRedirects: true});
  return Utilities.base64Encode(r.getContent());
}
