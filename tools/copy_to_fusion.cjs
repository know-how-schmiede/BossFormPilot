// Lokale Installation nur nach ausdruecklicher Bestaetigung; keine externen Pakete.
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const readline = require('node:readline/promises');
const { parseArgs } = require('node:util');

const REPO_ROOT = path.resolve(__dirname, '..');
const SOURCE_DIR = path.join(REPO_ROOT, 'fusion_addin', 'BossFormPilot');
const CONFIG_FILE = path.join(__dirname, 'fusion.local.json');
const EXCLUDED_DIRS = new Set(['__pycache__', '.vscode', '.git']);

function existingStat(file) {
  try {
    return fs.lstatSync(file);
  } catch (error) {
    if (error.code === 'ENOENT') return null;
    throw error;
  }
}

function assertNoLinks(file) {
  for (let current = path.resolve(file); ; current = path.dirname(current)) {
    const stat = existingStat(current);
    if (stat && stat.isSymbolicLink()) {
      throw new Error(`Symbolische Links oder Junctions sind als Kopierpfad nicht erlaubt: ${current}`);
    }
    if (path.dirname(current) === current) break;
  }
}

function isWithin(parent, child) {
  const relative = path.relative(parent, child);
  return relative === '' || (
    relative !== '..' && !relative.startsWith(`..${path.sep}`) && !path.isAbsolute(relative)
  );
}

function createPlan(fusionAddinsDir, sourceDir = SOURCE_DIR) {
  if (!fusionAddinsDir || !path.isAbsolute(fusionAddinsDir)) {
    throw new Error('Bitte den absoluten, vom Nutzer bestaetigten Fusion-AddIns-Ordner angeben.');
  }
  sourceDir = path.resolve(sourceDir);
  fusionAddinsDir = path.resolve(fusionAddinsDir);
  const addinName = path.basename(sourceDir);
  if (path.basename(fusionAddinsDir).toLowerCase() === addinName.toLowerCase()) {
    throw new Error(`Den uebergeordneten AddIns-Ordner angeben, nicht dessen Unterordner ${addinName}.`);
  }
  const destination = path.join(fusionAddinsDir, addinName);
  if (isWithin(sourceDir, destination) || isWithin(destination, sourceDir)) {
    throw new Error('Quelle und Ziel duerfen sich nicht ueberschneiden.');
  }
  assertNoLinks(sourceDir);
  assertNoLinks(destination);
  if (!existingStat(sourceDir)?.isDirectory()) throw new Error(`Quellordner fehlt: ${sourceDir}`);
  const parentStat = existingStat(fusionAddinsDir);
  if (parentStat && !parentStat.isDirectory()) throw new Error('Der AddIns-Pfad ist kein Ordner.');
  const destinationStat = existingStat(destination);
  if (destinationStat && !destinationStat.isDirectory()) throw new Error('Das Plugin-Ziel ist kein Ordner.');

  const files = [];
  function collect(directory) {
    for (const entry of fs.readdirSync(directory, { withFileTypes: true })) {
      if (EXCLUDED_DIRS.has(entry.name) || entry.name === '.gitkeep' || /\.py[co]$/i.test(entry.name)) continue;
      const source = path.join(directory, entry.name);
      if (entry.isSymbolicLink()) throw new Error(`Link in der Quelle nicht erlaubt: ${source}`);
      if (entry.isDirectory()) collect(source);
      else if (entry.isFile()) files.push(path.relative(sourceDir, source));
      else throw new Error(`Nicht unterstuetzter Dateityp: ${source}`);
    }
  }
  collect(sourceDir);
  files.sort();
  for (const file of [`${addinName}.py`, `${addinName}.manifest`, 'version.py']) {
    if (!files.includes(file)) throw new Error(`Erforderliche Plugin-Datei fehlt: ${file}`);
  }
  const versionSource = fs.readFileSync(path.join(sourceDir, 'version.py'), 'utf8');
  const definitions = [...versionSource.matchAll(/^__version__ = "([^"\r\n]+)"\r?$/gm)];
  if (definitions.length !== 1) throw new Error('Keine eindeutige Version in version.py.');
  const version = definitions[0][1];
  const manifest = JSON.parse(fs.readFileSync(path.join(sourceDir, `${addinName}.manifest`), 'utf8'));
  if (manifest.version !== version) throw new Error('Manifest und version.py haben unterschiedliche Versionen.');
  let overwriteCount = 0;
  for (const file of files) {
    const target = path.join(destination, file);
    assertNoLinks(target);
    const stat = existingStat(target);
    if (stat && !stat.isFile()) throw new Error(`Zieldatei ist kein regulaerer Dateipfad: ${target}`);
    if (stat) overwriteCount++;
  }
  return { sourceDir, fusionAddinsDir, destination, version, files, overwriteCount };
}

async function confirmAndCopy(plan, ask) {
  const answer = await ask(`Version ${plan.version} jetzt nach ${plan.destination} kopieren? Tippe JA: `);
  if (answer.trim().toUpperCase() !== 'JA') return { copied: false, count: 0 };

  // Nach der Bestaetigung Pfade und Versionsstand erneut pruefen.
  const freshPlan = createPlan(plan.fusionAddinsDir, plan.sourceDir);
  if (freshPlan.version !== plan.version || JSON.stringify(freshPlan.files) !== JSON.stringify(plan.files)) {
    throw new Error('Der Quellstand hat sich geaendert. Bitte die Vorschau und Bestaetigung wiederholen.');
  }
  for (const file of freshPlan.files) {
    const target = path.join(freshPlan.destination, file);
    assertNoLinks(target);
    fs.mkdirSync(path.dirname(target), { recursive: true });
    fs.copyFileSync(path.join(freshPlan.sourceDir, file), target);
  }
  return { copied: true, count: freshPlan.files.length };
}

async function main(args = process.argv.slice(2)) {
  const { values } = parseArgs({ args, options: {
    'fusion-addins-dir': { type: 'string' },
    'dry-run': { type: 'boolean', default: false },
    help: { type: 'boolean', default: false },
  } });
  if (values.help) {
    console.log('node tools/copy_to_fusion.cjs [--dry-run] [--fusion-addins-dir "ABSOLUTER ADDINS-ORDNER"]');
    console.log('Ohne Pfadargument wird tools/fusion.local.json mit dem Feld fusionAddinsDir gelesen.');
    console.log('Ohne JA werden keine Dateien kopiert. Es gibt keinen Schalter zum Ueberspringen der Nachfrage.');
    return;
  }
  let target = values['fusion-addins-dir'];
  if (!target && fs.existsSync(CONFIG_FILE)) {
    target = JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8')).fusionAddinsDir;
  }
  if (!target) throw new Error('Fusion-Zielordner unbekannt. Erst den Nutzer nach dem vollstaendigen Pfad fragen.');
  const plan = createPlan(target);
  console.log(`Quelle:  ${plan.sourceDir}`);
  console.log(`Ziel:    ${plan.destination}`);
  console.log(`Version: ${plan.version}; ${plan.files.length} Dateien, davon ${plan.overwriteCount} bereits vorhanden.`);
  console.log('Gleichnamige Dateien werden ueberschrieben; andere Zieldateien bleiben erhalten.');
  console.log('Python-Caches und die lokale VS-Code-Konfiguration werden nicht mitkopiert.');
  if (values['dry-run']) {
    for (const file of plan.files) console.log(`  ${file}`);
    console.log('Vorschau beendet. Keine Dateien oder Zielordner angelegt beziehungsweise veraendert.');
    return;
  }
  console.log('Das Add-in vor dem Kopieren in Fusion stoppen und danach erneut starten.');
  const terminal = readline.createInterface({ input: process.stdin, output: process.stdout });
  try {
    const result = await confirmAndCopy(plan, question => terminal.question(question));
    console.log(result.copied ? `${result.count} Dateien kopiert.` : 'Abgebrochen. Keine Dateien kopiert.');
  } finally {
    terminal.close();
  }
}

module.exports = { createPlan, confirmAndCopy };
if (require.main === module) {
  main().catch(error => {
    console.error(`Kopieren fehlgeschlagen: ${error.message}`);
    process.exitCode = 1;
  });
}
