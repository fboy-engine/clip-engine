'use strict';
/* A small fake of the Apps Script services that docs/apps_script/lauren2/Code.gs and Ox.gs use
 * (DriveApp, SpreadsheetApp, PropertiesService, LockService, UrlFetchApp, ScriptApp, Utilities, HtmlService).
 * The real .gs files are loaded unchanged into one vm context, the way Apps Script shares one global scope.
 * Nothing here touches the network, Drive or the sheet. */
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const DIR = path.join(__dirname, '..', 'docs', 'apps_script', 'lauren2');

function iter(list) {
  let i = 0;
  return { hasNext: () => i < list.length, next: () => list[i++] };
}

function blobOf(name, mime, bytes) {
  const b = { name, mime, bytes: bytes || [] };
  b.setName = (n) => { b.name = n; return b; };
  b.setContentType = (t) => { b.mime = t; return b; };
  b.getBytes = () => b.bytes;
  b.getContent = () => b.bytes;
  b.getContentType = () => b.mime;
  return b;
}

function makeEnv() {
  const env = { clock: { now: Date.parse('2026-12-08T08:00:00Z') }, renames: [], created: [], trashed: [], fetched: [], routes: [], nextId: 1 };
  const folders = [];
  const files = {};
  const props = {};
  const sheets = {};
  env.folders = folders; env.files = files; env.props = props; env.sheets = sheets;

  function newId(p) { return p + (env.nextId++); }

  function mkFile(folder, name, mime, bytes, desc) {
    const f = { id: newId('f'), name, mime: mime || 'video/mp4', desc: desc || '', created: env.clock.now + env.nextId, bytes: bytes || [1, 2, 3], trashed: false, parent: folder };
    files[f.id] = f;
    return f;
  }
  function fileApi(f) {
    return {
      getId: () => f.id, getName: () => f.name, getMimeType: () => f.mime, getDescription: () => f.desc,
      setDescription(d) { f.desc = d; return this; },
      getDateCreated: () => ({ getTime: () => f.created }),
      getSize: () => f.bytes.length,
      getBlob: () => blobOf(f.name, f.mime, f.bytes),
      getParents: () => iter(f.parent && !f.parent.trashed ? [folderApi(f.parent)] : []),
      setTrashed(t) { f.trashed = !!t; if (t) env.trashed.push(f.name); return this; },
    };
  }
  function folderApi(fo) {
    const live = () => Object.values(files).filter((f) => f.parent === fo && !f.trashed);
    return {
      getId: () => fo.id, getName: () => fo.name,
      setName(n) { env.renames.push([fo.name, n, fo.id]); fo.name = n; return this; },
      getFiles: () => iter(live().map(fileApi)),
      getFilesByName: (n) => iter(live().filter((f) => f.name === n).map(fileApi)),
      createFile(blob) { return fileApi(mkFile(fo, blob.name, blob.mime, blob.bytes)); },
    };
  }
  env.addFolder = (name) => { const fo = { id: newId('d'), name, trashed: false }; folders.push(fo); return fo; };
  env.addFile = (fo, name, o) => { o = o || {}; const f = mkFile(fo, name, o.mime || (name.endsWith('.jpg') ? 'image/jpeg' : 'video/mp4'), o.bytes, o.desc); if (o.created) f.created = o.created; return f; };
  env.live = (fo) => Object.values(files).filter((f) => f.parent === fo && !f.trashed).map((f) => f.name).sort();
  env.folderNamed = (n) => folders.filter((f) => f.name === n && !f.trashed);

  const DriveApp = {
    getFoldersByName: (n) => iter(folders.filter((f) => f.name === n && !f.trashed).map(folderApi)),
    createFolder(n) { const fo = env.addFolder(n); env.created.push(n); return folderApi(fo); },
    getFileById(id) { const f = files[id]; if (!f) throw new Error('No item with the given ID could be found: ' + id); return fileApi(f); },
  };

  env.sheetWrites = [];
  function sheetApi(name) {
    const sh = sheets[name];
    const width = () => sh.rows.reduce((m, r) => Math.max(m, r.length), 0);
    const put = (r, c, v) => { while (sh.rows.length < r) sh.rows.push([]); const row = sh.rows[r - 1]; while (row.length < c) row.push(''); row[c - 1] = v; env.sheetWrites.push([name, r, c, v]); };
    return {
      getRange(a, b, c) {
        if (typeof a === 'string') return { setNumberFormat() {} };
        if (c === undefined) {
          return { getValue: () => { const r = sh.rows[a - 1]; return r && r[b - 1] !== undefined ? r[b - 1] : ''; }, setValue(v) { put(a, b, v); } };
        }
        return { setValues(vals) { vals.forEach((vr, i) => vr.forEach((v, j) => put(a + i, b + j, v))); } };
      },
      getDataRange: () => ({ getValues: () => sh.rows.map((r) => { const o = r.slice(); while (o.length < width()) o.push(''); return o; }) }),
      appendRow(arr) { sh.rows.push(arr.slice()); env.sheetWrites.push([name, 'append', arr.slice()]); },
    };
  }
  env.addSheet = (name, rows) => { sheets[name] = { rows: (rows || []).map((r) => r.slice()) }; };
  const ss = {
    getSheetByName: (n) => (sheets[n] ? sheetApi(n) : null),
    insertSheet(n) { env.addSheet(n, []); env.sheetWrites.push([n, 'insertSheet']); return sheetApi(n); },
  };
  const SpreadsheetApp = { openById: () => ss, flush() {} };

  const PropertiesService = { getScriptProperties: () => ({
    getProperty: (k) => (k in props ? props[k] : null),
    setProperty(k, v) { props[k] = String(v); },
    deleteProperty(k) { delete props[k]; },
  }) };

  env.lockBusy = { script: false, user: false };
  env.lockTries = [];
  const lock = (kind) => () => ({ tryLock: (ms) => { env.lockTries.push([kind, ms]); return !env.lockBusy[kind]; }, releaseLock() {} });
  const LockService = { getScriptLock: lock('script'), getUserLock: lock('user') };

  function response(code, body) {
    const text = typeof body === 'string' ? body : JSON.stringify(body);
    return { getResponseCode: () => code, getContentText: () => text,
             getContent: () => (Array.isArray(body) ? body : [text.length]),
             getBlob: () => blobOf('download', 'application/octet-stream', Array.isArray(body) ? body : [9, 9, 9]) };
  }
  env.response = response;
  env.route = (match, handler) => env.routes.push([match, handler]);
  const UrlFetchApp = { fetch(url, o) {
    env.fetched.push(url);
    for (const [m, h] of env.routes) if (typeof m === 'string' ? url.indexOf(m) === 0 : m.test(url)) return h(url, o || {});
    return response(404, 'not found');
  } };

  const triggers = [];
  env.triggers = triggers;
  const ScriptApp = {
    getOAuthToken: () => 'token',
    getProjectTriggers: () => triggers.map((t) => ({ getHandlerFunction: () => t })),
    newTrigger: (fn) => ({ timeBased: () => ({ everyMinutes: () => ({ create() { triggers.push(fn); } }) }) }),
  };
  const Utilities = { base64Encode: (b) => Buffer.from(b).toString('base64'), newBlob: (bytes, mime, name) => blobOf(name, mime, Array.from(bytes)) };
  const HtmlService = { createHtmlOutputFromFile: () => ({ setTitle() { return this; }, addMetaTag() { return this; } }) };

  class FakeDate extends Date {
    constructor(...a) { if (a.length) super(...a); else super(env.clock.now); }
    static now() { return env.clock.now; }
  }
  const sandbox = { DriveApp, SpreadsheetApp, PropertiesService, LockService, UrlFetchApp, ScriptApp, Utilities, HtmlService, Date: FakeDate, console };
  env.ctx = vm.createContext(sandbox);
  env.load = (list) => { list.forEach((f) => vm.runInContext(fs.readFileSync(f, 'utf8'), env.ctx, { filename: path.basename(f) })); return env; };
  env.call = (fn, ...args) => { env.ctx.__args = args; return vm.runInContext(fn + '.apply(null, __args)', env.ctx); };
  env.json = (v) => JSON.parse(JSON.stringify(v));
  return env;
}

module.exports = { makeEnv, blobOf, DIR, CODE: path.join(DIR, 'Code.gs'), OX: path.join(DIR, 'Ox.gs') };
