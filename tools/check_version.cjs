// Versionsabgleich ohne Fusion oder externe Pakete.
'use strict';

const fs = require('node:fs');
const path = require('node:path');

function checkVersion() {
  const repoRoot = path.resolve(__dirname, '..');
  const source = fs.readFileSync(
    path.join(repoRoot, 'fusion_addin/BossFormPilot/version.py'), 'utf8'
  );
  const definitions = [...source.matchAll(/^__version__ = "([^"\r\n]+)"\r?$/gm)];
  if (definitions.length !== 1) {
    throw new Error('version.py muss genau eine Definition __version__ = "..." enthalten.');
  }
  const version = definitions[0][1];
  const documents = [
    'README.md', 'docu/ROADMAP.md', 'docu/BossFormPilot_CODEX_Arbeitsanleitung.md',
    'docu/SCREENSHOTS.md', 'tests/MANUELLE_TESTS.md',
  ];
  for (const document of documents) {
    const content = fs.readFileSync(path.join(repoRoot, document), 'utf8');
    const matches = [...content.matchAll(/^Projektversion: `([^`\r\n]+)`\r?$/gm)];
    if (matches.length !== 1 || matches[0][1] !== version) {
      throw new Error(`Versionsangabe in ${document} fehlt, ist mehrdeutig oder weicht von ${version} ab.`);
    }
    console.log(`OK: ${document} verwendet Version ${version}.`);
  }
  const manifestPath = path.join(repoRoot, 'fusion_addin/BossFormPilot/BossFormPilot.manifest');
  const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
  if (manifest.version !== version) {
    throw new Error(`Manifest-Version ${manifest.version} weicht von ${version} ab.`);
  }
  console.log(`OK: BossFormPilot.manifest verwendet Version ${version}.`);
  console.log(`Versionsabgleich erfolgreich: ${version}. Die Anzeige im Plugin ist in Fusion zu pruefen.`);
}

try {
  checkVersion();
} catch (error) {
  console.error(`Versionspruefung fehlgeschlagen: ${error.message}`);
  process.exitCode = 1;
}
