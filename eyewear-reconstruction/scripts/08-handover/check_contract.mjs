// Item 8 check: does three.js r160's glTF reader keep (1) empty anchor nodes with their names and
// rotations, (2) node extras as userData, (3) asset extras, and (4) metres as written?
// Builds a tiny GLB in memory (one triangle as "rim_L", an empty node "anchor_nose_L" with extras and a
// rotation, asset.extras), parses it with the project's own copy of three.js r160 + GLTFLoader
// (try-ON/scripts/frame3d/web/, read only), and prints what came back.
// Usage: node check_contract.mjs   (prepare.ps1 first copies the reader with Node-friendly imports)
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const here = path.dirname(fileURLToPath(import.meta.url));
const tmp = path.join(here, '..', '..', 'work', '08-tmp');
const THREE = await import(path.join(tmp, 'three.module.min.js').replace(/\\/g, '/').replace(/^([A-Za-z]):/, 'file:///$1:'));
const { GLTFLoader } = await import(path.join(tmp, 'GLTFLoader.js').replace(/\\/g, '/').replace(/^([A-Za-z]):/, 'file:///$1:'));

// --- a tiny GLB: one triangle 30 mm wide (in metres) ---
const pos = new Float32Array([0, 0, 0, 0.030, 0, 0, 0, 0.010, 0]);
const bin = Buffer.from(pos.buffer);
const s = Math.SQRT1_2; // 90 degrees about Y
const json = {
  asset: { version: '2.0', generator: 'item8-check', extras: { scale_source: 'ID-1 card', confidence: 'RELIABLE' } },
  scene: 0,
  scenes: [{ nodes: [0, 1] }],
  nodes: [
    { name: 'rim_L', mesh: 0, extras: { label: 'MEASURED' } },
    { name: 'anchor_nose_L', translation: [0.004, -0.006, -0.008], rotation: [0, s, 0, s], extras: { label: 'INFERRED', rule: 'symmetry' } },
  ],
  meshes: [{ primitives: [{ attributes: { POSITION: 0 } }] }],
  accessors: [{ bufferView: 0, componentType: 5126, count: 3, type: 'VEC3', min: [0, 0, 0], max: [0.03, 0.01, 0] }],
  bufferViews: [{ buffer: 0, byteOffset: 0, byteLength: bin.length }],
  buffers: [{ byteLength: bin.length }],
};
let js = Buffer.from(JSON.stringify(json));
while (js.length % 4) js = Buffer.concat([js, Buffer.from(' ')]);
const total = 12 + 8 + js.length + 8 + bin.length;
const head = Buffer.alloc(12); head.writeUInt32LE(0x46546C67, 0); head.writeUInt32LE(2, 4); head.writeUInt32LE(total, 8);
const jh = Buffer.alloc(8); jh.writeUInt32LE(js.length, 0); jh.writeUInt32LE(0x4E4F534A, 4);
const bh = Buffer.alloc(8); bh.writeUInt32LE(bin.length, 0); bh.writeUInt32LE(0x004E4942, 4);
const glb = Buffer.concat([head, jh, js, bh, bin]);
const ab = glb.buffer.slice(glb.byteOffset, glb.byteOffset + glb.length);

const gltf = await new GLTFLoader().parseAsync(ab, '');
const root = gltf.scene;
const rim = root.getObjectByName('rim_L');
const anc = root.getObjectByName('anchor_nose_L');
const box = new THREE.Box3().setFromObject(rim);
const out = {
  three_revision: THREE.REVISION,
  rim_found: !!rim, rim_is_mesh: rim?.isMesh, rim_userData: rim?.userData,
  rim_width_m: +(box.max.x - box.min.x).toFixed(6),
  anchor_found: !!anc, anchor_type: anc?.type, anchor_position: anc?.position.toArray(),
  anchor_quaternion: anc?.quaternion.toArray().map((v) => +v.toFixed(6)), anchor_userData: anc?.userData,
  asset_extras: gltf.asset?.extras ?? null,
  scene_userData: root.userData,
};
console.log(JSON.stringify(out, null, 1));
