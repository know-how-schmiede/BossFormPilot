'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const { createPlan, confirmAndCopy } = require('../tools/copy_to_fusion.cjs');

const TEST_ROOT = __dirname;
const SCRIPT = path.resolve(__dirname, '../tools/copy_to_fusion.cjs');

function fixture(t) {
  const root = fs.mkdtempSync(path.join(TEST_ROOT, '.copy-test-'));
  t.after(() => {
    const resolved = fs.realpathSync(root);
    if (path.dirname(resolved) !== fs.realpathSync(TEST_ROOT) || !path.basename(resolved).startsWith('.copy-test-')) {
      throw new Error('Testbereinigung ausserhalb des vorgesehenen Testordners abgelehnt.');
    }
    fs.rmSync(resolved, { recursive: true, force: true });
  });
  const source = path.join(root, 'source', 'BossFormPilot');
  const addins = path.join(root, 'Fusion AddIns');
  const destination = path.join(addins, 'BossFormPilot');
  fs.mkdirSync(source, { recursive: true });
  fs.writeFileSync(path.join(source, 'BossFormPilot.py'), '# entry\n');
  fs.writeFileSync(path.join(source, 'version.py'), '__version__ = "0.1.1"\n');
  fs.writeFileSync(path.join(source, 'BossFormPilot.manifest'), JSON.stringify({ version: '0.1.1' }));
  return { root, source, addins, destination };
}

test('Unbekannte und relative Zielpfade werden ohne Schreibzugriff abgelehnt', t => {
  const f = fixture(t);
  assert.throws(() => createPlan(undefined, f.source), /absoluten/);
  assert.throws(() => createPlan('relativer-ordner', f.source), /absoluten/);
  assert.equal(fs.existsSync(f.addins), false);
});

test('Planung legt auch einen fehlenden Zielordner noch nicht an', t => {
  const f = fixture(t);
  const plan = createPlan(f.addins, f.source);
  assert.equal(plan.destination, f.destination);
  assert.equal(plan.version, '0.1.1');
  assert.equal(fs.existsSync(f.addins), false);
});

test('Ablehnung oder leere Antwort erzeugt keine Zieldateien', async t => {
  const f = fixture(t);
  const plan = createPlan(f.addins, f.source);
  for (const answer of ['', 'nein', 'yes']) {
    assert.deepEqual(await confirmAndCopy(plan, async () => answer), { copied: false, count: 0 });
    assert.equal(fs.existsSync(f.addins), false);
  }
});

test('Bestaetigte Kopie enthaelt Ressourcen und ueberschreibt nur passende Dateien', async t => {
  const f = fixture(t);
  fs.mkdirSync(path.join(f.source, 'resources'), { recursive: true });
  fs.writeFileSync(path.join(f.source, 'resources', 'icon.png'), Buffer.from([0, 1, 2, 255]));
  for (const dir of ['__pycache__', '.vscode']) {
    fs.mkdirSync(path.join(f.source, dir));
    fs.writeFileSync(path.join(f.source, dir, 'local.txt'), 'nicht kopieren');
  }
  fs.writeFileSync(path.join(f.source, 'module.pyc'), 'nicht kopieren');
  fs.mkdirSync(f.destination, { recursive: true });
  fs.writeFileSync(path.join(f.destination, 'BossFormPilot.py'), 'alter Code');
  fs.writeFileSync(path.join(f.destination, 'nutzerdatei.txt'), 'behalten');
  const plan = createPlan(f.addins, f.source);
  assert.equal(plan.overwriteCount, 1);
  const result = await confirmAndCopy(plan, async question => {
    assert.match(question, /0\.1\.1/);
    assert.ok(question.includes(f.destination));
    assert.equal(fs.readFileSync(path.join(f.destination, 'BossFormPilot.py'), 'utf8'), 'alter Code');
    return 'JA';
  });
  assert.equal(result.copied, true);
  assert.equal(fs.readFileSync(path.join(f.destination, 'BossFormPilot.py'), 'utf8'), '# entry\n');
  assert.deepEqual(fs.readFileSync(path.join(f.destination, 'resources', 'icon.png')), Buffer.from([0, 1, 2, 255]));
  assert.equal(fs.readFileSync(path.join(f.destination, 'nutzerdatei.txt'), 'utf8'), 'behalten');
  for (const excluded of ['__pycache__', '.vscode', 'module.pyc']) {
    assert.equal(fs.existsSync(path.join(f.destination, excluded)), false);
  }
});

test('CLI-Vorschau veraendert den angegebenen Zielordner nicht', t => {
  const f = fixture(t);
  const output = execFileSync(process.execPath, [SCRIPT, '--dry-run', '--fusion-addins-dir', f.addins], { encoding: 'utf8' });
  assert.match(output, /Vorschau beendet/);
  assert.ok(output.includes(f.destination));
  assert.equal(fs.existsSync(f.addins), false);
});

test('Versionskonflikt zwischen Manifest und version.py verhindert die Kopie', t => {
  const f = fixture(t);
  fs.writeFileSync(path.join(f.source, 'BossFormPilot.manifest'), '{"version":"9.9.9"}');
  assert.throws(() => createPlan(f.addins, f.source), /unterschiedliche Versionen/);
  assert.equal(fs.existsSync(f.addins), false);
});

test('Ziel-Junctions werden abgelehnt statt ihrem Verweis zu folgen', t => {
  const f = fixture(t);
  fs.mkdirSync(f.addins);
  const other = path.join(f.root, 'anderer-ordner');
  fs.mkdirSync(other);
  fs.symlinkSync(other, f.destination, process.platform === 'win32' ? 'junction' : 'dir');
  assert.throws(() => createPlan(f.addins, f.source), /Links oder Junctions/);
  assert.deepEqual(fs.readdirSync(other), []);
});

test('Quelle und Ziel duerfen nicht derselbe Ordner sein', t => {
  const f = fixture(t);
  assert.throws(() => createPlan(path.dirname(f.source), f.source), /ueberschneiden/);
});

test('Versionswechsel waehrend der Nachfrage erfordert erneute Bestaetigung', async t => {
  const f = fixture(t);
  const plan = createPlan(f.addins, f.source);
  await assert.rejects(confirmAndCopy(plan, async () => {
    fs.writeFileSync(path.join(f.source, 'version.py'), '__version__ = "0.1.2"\n');
    fs.writeFileSync(path.join(f.source, 'BossFormPilot.manifest'), '{"version":"0.1.2"}');
    return 'JA';
  }), /Quellstand hat sich geaendert/);
  assert.equal(fs.existsSync(f.addins), false);
});
