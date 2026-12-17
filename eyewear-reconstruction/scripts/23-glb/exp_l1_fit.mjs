// FIT of the arm's length to bend (l1) on the closed-arm folded photo (2026-12-17, owner's "yes do it" after 23-glb.md 16).
// Why a fit: with the side-photo skeleton (l1 97.97 mm, angled view) the crossing arm's top edge in the closed render has
// the photo's slope (about 0.62 vs 0.65) but sits about 1.9 mm too far toward the other side; the hinges agree within
// 0.7 mm. The folded photo is the only view with the arms flat to the camera. Builds variants with l1 in a list (drop
// angle = the side photo's, everything else as the real build) into results/23-glb/exp/l1-fit/<l1>/ (real models not
// touched); exp_l1_fit.py renders and measures them.   Usage: node exp_l1_fit.mjs <frame name> <l1,l1,...>
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { FrameModelBuilder } from './frame_builder.mjs';
import { exportGlb } from './glb_writer.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(HERE, '../..');
const THREE_DIR = path.resolve(ROOT, '../3D_Specs_try_on/node_modules/three');
const THREE = await import(pathToFileURL(path.join(THREE_DIR, 'build/three.module.js')).href);
const { GLTFExporter } = await import(pathToFileURL(path.join(THREE_DIR, 'examples/jsm/exporters/GLTFExporter.js')).href);
const J = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
const [name, list] = process.argv.slice(2);
const rec = J('results/22-final-check/final-29.json').records.find((r) => r.identity.name === name);
if (!rec) { console.error('unknown frame'); process.exit(2); }
const choices = J('results/23-glb/render-choices.json'), prints = J('results/23-glb/prints/prints.json'), logos = J('results/23-glb/prints/logos.json');
const presets = J('results/20-look/render-presets.json').metal_by_colour_word, pid = rec.identity.product_id;
const z = rec.parts.temple.right.root.value[2], L = rec.parts.temple.temple_length_L.value;
const out = [];
for (const l1 of list.split(',').map(Number)) {
  const profiles = J('results/23-glb/arm-profiles.json').frames;
  profiles[pid].skeleton.bend_fraction_of_path = (l1 + z) / (z + L);     // the builder's own skeleton path, l1 set here
  const b = new FrameModelBuilder(THREE, rec, choices).addFront().addLenses().addHinges().addTemples(profiles).addHingeHousings()
    .addArmMarks(presets).addNosePads().addPrint(prints).addLogo(logos).addFold().build();
  const dir = path.join(ROOT, `results/23-glb/exp/l1-fit/l1-${String(l1).replace('.', 'p')}`); fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, `${pid}.glb`), Buffer.from(await exportGlb(THREE, GLTFExporter, b.group)));
  fs.writeFileSync(path.join(dir, 'index.json'), JSON.stringify([{ product_id: pid, name, shop: rec.identity.shop }]));
  fs.writeFileSync(path.join(dir, `${pid}-build.json`), JSON.stringify({ note: 'l1 fit variant (exp_l1_fit.mjs)', fold: b.report.fold }));
  out.push({ l1, folder: path.relative(ROOT, dir).replaceAll('\\', '/'), fold: b.report.fold }); console.log(JSON.stringify(out.at(-1)));
}
fs.writeFileSync(path.join(ROOT, 'results/23-glb/exp/l1-fit/variants.json'), JSON.stringify({ frame: name, product_id: pid, variants: out }, null, 1));
