// Erzeugt die ausgelieferten SVG-Symbole aus der zentralen Vektorvorlage.
'use strict';

const fs = require('node:fs');
const path = require('node:path');

const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'images/BossFormPilot.svg'), 'utf8');
if (!source.includes('width="32" height="32"') || !source.includes('viewBox="0 0 32 32"')) {
  throw new Error('Die SVG-Vorlage muss width="32" height="32" und viewBox="0 0 32 32" enthalten.');
}
const addin = 'fusion_addin/BossFormPilot';
const resources = `${addin}/commands/commandDialog/resources/bossformpilot`;
const outputs = [
  [`${resources}/16x16.svg`, 16],
  [`${resources}/32x32.svg`, 32],
  [`${addin}/BossFormPilot.svg`, 128],
];
for (const [file, size] of outputs) {
  const destination = path.join(root, file);
  fs.mkdirSync(path.dirname(destination), { recursive: true });
  fs.writeFileSync(destination, source.replace(
    'width="32" height="32"', `width="${size}" height="${size}"`
  ), 'utf8');
  console.log(`Erzeugt: ${file}`);
}
