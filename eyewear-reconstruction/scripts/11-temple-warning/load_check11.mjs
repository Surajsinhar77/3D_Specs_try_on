// Item 11 (copy of item 10's load_check.mjs, scratch path changed): load every GLB in a folder with three.js r160's GLTFLoader (Node), report per file: loaded or
// error, node names, meshes, triangles, bounding box (metres), anchors kept, userData labels, asset extras.
// Usage: node load_check.mjs DIR OUT.json      (run prepare_three.ps1 first)
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const here = path.dirname(fileURLToPath(import.meta.url));
const tmp = path.join(here, '..', '..', 'work', '11-tmp', 'three');
const url = (p) => p.replace(/\\/g, '/').replace(/^([A-Za-z]):/, 'file:///$1:');
const THREE = await import(url(path.join(tmp, 'three.module.min.js')));
const { GLTFLoader } = await import(url(path.join(tmp, 'GLTFLoader.js')));

const dir = process.argv[2];
const outPath = process.argv[3];
const res = { three_revision: THREE.REVISION, files: [] };
for (const f of readdirSync(dir).filter((n) => n.endsWith('.glb')).sort()) {
  const e = { file: f };
  try {
    const buf = readFileSync(path.join(dir, f));
    const ab = buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.length);
    const gltf = await new GLTFLoader().parseAsync(ab, '');
    let tris = 0; const meshes = []; const anchors = []; let labelled = 0;
    gltf.scene.traverse((o) => {
      if (o.isMesh) {
        const g = o.geometry; tris += (g.index ? g.index.count : g.attributes.position.count) / 3;
        meshes.push(o.name); if (o.userData && o.userData.label) labelled += 1;
      } else if (o.name && o.name.startsWith('anchor_')) anchors.push(o.name);
    });
    const box = new THREE.Box3().setFromObject(gltf.scene);
    e.loaded = true; e.meshes = meshes; e.triangles = tris; e.anchors = anchors; e.meshes_with_label = labelled;
    e.size_m = [box.max.x - box.min.x, box.max.y - box.min.y, box.max.z - box.min.z].map((v) => +v.toFixed(4));
    e.asset_extras_kept = !!(gltf.asset && gltf.asset.extras && gltf.asset.extras.units === 'metres');
  } catch (err) { e.loaded = false; e.error = String(err); }
  res.files.push(e);
}
writeFileSync(outPath, JSON.stringify(res, null, 1));
console.log(JSON.stringify({ three: res.three_revision, n: res.files.length, loaded: res.files.filter((x) => x.loaded).length }));
