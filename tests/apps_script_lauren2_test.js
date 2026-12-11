'use strict';
/* Lauren side of docs/apps_script/lauren2: the folder rename (Lauren Hamden / ClipPool -> Lauren) happens in place,
 * and the page's list, approve, cleanup, preview chunks and sync still work from the renamed folder.
 * Runs the real Code.gs under tests/apps_script_mock.js. Nothing touches Drive, the sheet or the network. */
const test = require('node:test');
const assert = require('node:assert/strict');
const { makeEnv, CODE } = require('./apps_script_mock.js');

const LINK = 'https://www.instagram.com/reel/AbC123/';

function lauren(folderNames) {
  const env = makeEnv().load([CODE]);
  env.addSheet('Campaign', []);
  const made = (folderNames || []).map((n) => env.addFolder(n));
  return Object.assign(env, { made });
}
function seed(env, fo) {
  ['clip-1', 'clip-2'].forEach((s) => { env.addFile(fo, s + '.mp4'); env.addFile(fo, s + '.pv.mp4'); });
}

test('a folder already named Lauren is used as it is', () => {
  const env = lauren(['Lauren']);
  const f = env.call('pool_');
  assert.equal(f.getId(), env.made[0].id);
  assert.deepEqual(env.renames, []);
  assert.deepEqual(env.created, []);
});

for (const old of ['Lauren Hamden', 'ClipPool']) {
  test('the existing folder "' + old + '" is renamed in place, clips stay in it', () => {
    const env = lauren([old]);
    seed(env, env.made[0]);
    const f = env.call('pool_');
    assert.equal(f.getId(), env.made[0].id, 'same folder, not a copy');
    assert.deepEqual(env.renames, [[old, 'Lauren', env.made[0].id]]);
    assert.deepEqual(env.created, []);
    assert.deepEqual(env.live(env.made[0]), ['clip-1.mp4', 'clip-1.pv.mp4', 'clip-2.mp4', 'clip-2.pv.mp4']);
    assert.equal(env.folderNamed(old).length, 0);
    env.call('pool_');                                           // a second call finds it by its new name
    assert.equal(env.renames.length, 1);
  });
}

test('no folder at all: Lauren is created once', () => {
  const env = lauren([]);
  env.call('pool_');
  env.call('pool_');
  assert.deepEqual(env.created, ['Lauren']);
  assert.deepEqual(env.renames, []);
});

for (const [label, names] of [['two folders named Lauren', ['Lauren', 'Lauren']],
                              ['two folders named Lauren Hamden', ['Lauren Hamden', 'Lauren Hamden']],
                              ['Lauren Hamden and ClipPool together', ['Lauren Hamden', 'ClipPool']]]) {
  test('stops without renaming or creating: ' + label, () => {
    const env = lauren(names);
    assert.throws(() => env.call('pool_'), /Stopped/);
    assert.deepEqual(env.renames, []);
    assert.deepEqual(env.created, []);
  });
}

test('Lauren page flow after the rename: list, approve, posted link, cleanup', () => {
  const env = lauren(['Lauren Hamden']);
  seed(env, env.made[0]);
  let st = env.json(env.call('getState'));
  assert.equal(st.phase, 'list');
  assert.deepEqual(st.clips.map((c) => c.name).sort(), ['clip-1', 'clip-2']);
  assert.ok(st.clips.every((c) => c.pv), 'every card has its small preview file');
  assert.equal(env.renames.length, 1);

  const pick = st.clips.find((c) => c.name === 'clip-1');
  const r = env.json(env.call('decide', pick.id, 'approve'));
  assert.equal(r.ok, true);
  assert.equal(r.state.phase, 'waiting');
  const review = env.sheets.Review.rows;                          // rows made by Code.gs live in its own vm realm: compare as JSON
  assert.deepEqual(env.json(review[0]), ['file_id', 'name', 'state', 'link']);
  assert.deepEqual(env.json(review[1]).slice(0, 3), [pick.id, 'clip-1.mp4', 'APPROVED']);

  review[1] = [pick.id, 'clip-1.mp4', 'POSTED', LINK, '2026-12-08T08:01:00Z'];       // what the engine writes
  st = env.json(env.call('getState'));
  assert.equal(st.phase, 'link');
  assert.equal(st.link, LINK);
  assert.deepEqual(env.trashed.sort(), ['clip-1.mp4', 'clip-1.pv.mp4']);
  assert.deepEqual(env.live(env.made[0]), ['clip-2.mp4', 'clip-2.pv.mp4']);
});

test('delete still works and keep was removed on purpose', () => {
  const env = lauren(['Lauren']);
  seed(env, env.made[0]);
  const st = env.json(env.call('getState'));
  const [a, b] = st.clips;
  const kept = env.json(env.call('decide', a.id, 'keep'));       // the page has no Keep button any more
  assert.equal(kept.ok, false);
  assert.match(kept.message, /Unknown action/);
  assert.equal(env.json(env.call('decide', b.id, 'delete')).ok, true);
  assert.deepEqual(env.trashed.sort(), [b.name + '.mp4', b.name + '.pv.mp4']);
});

test('preview chunks are served only for files inside the pool folder', () => {
  const env = lauren(['Lauren']);
  const inside = env.addFile(env.made[0], 'clip-1.pv.mp4', { bytes: [1, 2, 3, 4] });
  const outside = env.addFile(env.addFolder('Other'), 'secret.mp4');
  let seen = null;
  env.route('https://www.googleapis.com/drive/v3/files/', (url, o) => { seen = o; return env.response(200, [7, 8, 9]); });
  assert.equal(env.call('clipChunk', inside.id, 0, 2), Buffer.from([7, 8, 9]).toString('base64'));
  assert.equal(seen.headers.Range, 'bytes=0-2');
  assert.throws(() => env.call('clipChunk', outside.id, 0, 2), /Not a pool clip/);
});

test('syncPool copies new release clips into the renamed folder and skips ones already copied', () => {
  const env = lauren(['Lauren Hamden']);
  const assets = [{ id: 11, name: 'clip-a.mp4', created_at: '2026-12-01T00:00:00Z', browser_download_url: 'https://dl/clip-a.mp4' },
                  { id: 12, name: 'clip-a.pv.mp4', created_at: '2026-12-01T00:00:01Z', browser_download_url: 'https://dl/clip-a.pv.mp4' }];
  env.route('https://api.github.com/repos/fboy-engine/clip-engine/releases/tags/pool', () => env.response(200, { assets }));
  env.route('https://dl/', () => env.response(200, [5, 5, 5]));
  assert.deepEqual(env.json(env.call('syncPool')), { ok: true, added: 2 });
  assert.deepEqual(env.live(env.made[0]), ['clip-a.mp4', 'clip-a.pv.mp4']);
  assert.deepEqual(env.json(env.call('syncPool')), { ok: true, added: 0 });
  assert.equal(env.folderNamed('Lauren').length, 1);
});
