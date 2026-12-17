// Part 11 (GLB) small test T1 (2026-12-17; rules fixed BEFORE the run): can Node, with the three.js already on this PC
// (3D_Specs_try_on/node_modules/three 0.187.0, READ ONLY: nothing installed, nothing in the app folder changed), write a GLB?
// Shape: a 140 x 45 mm plate, 5 mm deep, with two 50 x 35 mm rectangular holes (like a front with lens openings), built
// in mm and scaled to metres (glTF unit). (a) GLTFExporter as is; (b) only if (a) fails: a minimal FileReader stand-in
// (readAsArrayBuffer / readAsDataURL from Blob.arrayBuffer()), written here, used only by this test.
// PASS: the GLB parses back with three's GLTFLoader; bounding box 0.140 x 0.045 x 0.005 m within 0.0001 m; and the
// front-face area equals plate area minus hole area within 1 %.
// Output: results/23-glb/exp/t1.json and work/tmp/t1.glb (scratch, deleted at the end).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '../..');                                   // eyewear-reconstruction
const THREE_DIR = path.resolve(ROOT, '../3D_Specs_try_on/node_modules/three');
const THREE = await import(path.join(THREE_DIR, 'build/three.module.js').replace(/\\/g, '/').replace(/^([A-Z]):/, 'file:///$1:'));
const { GLTFExporter } = await import(path.join(THREE_DIR, 'examples/jsm/exporters/GLTFExporter.js').replace(/\\/g, '/').replace(/^([A-Z]):/, 'file:///$1:'));
const { GLTFLoader } = await import(path.join(THREE_DIR, 'examples/jsm/loaders/GLTFLoader.js').replace(/\\/g, '/').replace(/^([A-Z]):/, 'file:///$1:'));

function plate() {
  const s = new THREE.Shape([[-70, -22.5], [70, -22.5], [70, 22.5], [-70, 22.5]].map(([x, y]) => new THREE.Vector2(x, y)));
  for (const cx of [-30, 30]) {
    s.holes.push(new THREE.Path([[cx - 25, -17.5], [cx - 25, 17.5], [cx + 25, 17.5], [cx + 25, -17.5]].map(([x, y]) => new THREE.Vector2(x, y))));
  }
  const g = new THREE.ExtrudeGeometry(s, { depth: 5, bevelEnabled: false });
  g.scale(0.001, 0.001, 0.001);                                              // mm -> m
  const mesh = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: 0x050505, roughness: 0.15 }));
  const scene = new THREE.Scene(); scene.add(mesh); return scene;
}

function exportGlb(scene) {
  return new Promise((resolve, reject) => new GLTFExporter().parse(scene, resolve, reject, { binary: true }));
}

function faceArea(geo) {                                                     // area of triangles whose normal is +z
  const p = geo.attributes.position; const idx = geo.index; let a = 0;
  const n = idx ? idx.count : p.count;
  const v = (i) => new THREE.Vector3().fromBufferAttribute(p, idx ? idx.getX(i) : i);
  for (let i = 0; i < n; i += 3) {
    const A = v(i), B = v(i + 1), C = v(i + 2);
    const c = new THREE.Vector3().subVectors(B, A).cross(new THREE.Vector3().subVectors(C, A));
    if (c.z > 0 && Math.abs(c.z) > 0.99 * c.length()) a += c.length() / 2;
  }
  return a;
}

const res = { date: '2026-12-17', three: THREE.REVISION, node: process.version };
let buf = null;
try { buf = await exportGlb(plate()); res.a_as_is = 'ok'; } catch (e) { res.a_as_is = `FAILED: ${e.message || e}`; }
if (!buf) {
  globalThis.FileReader = class {                                            // minimal stand-in, test only
    readAsArrayBuffer(blob) { blob.arrayBuffer().then((b) => { this.result = b; this.onloadend && this.onloadend(); this.onload && this.onload(); }); }
    readAsDataURL(blob) { blob.arrayBuffer().then((b) => { this.result = 'data:application/octet-stream;base64,' + Buffer.from(b).toString('base64'); this.onloadend && this.onloadend(); this.onload && this.onload(); }); }
  };
  try { buf = await exportGlb(plate()); res.b_with_stand_in = 'ok'; } catch (e) { res.b_with_stand_in = `FAILED: ${e.message || e}`; }
}
if (buf) {
  const ab = buf instanceof ArrayBuffer ? buf : buf.buffer;
  const tmp = path.join(ROOT, 'work/tmp'); fs.mkdirSync(tmp, { recursive: true });
  fs.writeFileSync(path.join(tmp, 't1.glb'), Buffer.from(ab));
  res.glb_bytes = ab.byteLength;
  const gltf = await new Promise((resolve, reject) => new GLTFLoader().parse(ab, '', resolve, reject));
  const box = new THREE.Box3().setFromObject(gltf.scene); const size = box.getSize(new THREE.Vector3());
  res.size_m = [size.x, size.y, size.z].map((x) => +x.toFixed(6));
  let mesh = null; gltf.scene.traverse((o) => { if (o.isMesh) mesh = o; });
  const area = faceArea(mesh.geometry); const want = 0.140 * 0.045 - 2 * 0.050 * 0.035;
  res.front_area_m2 = +area.toFixed(8); res.expected_area_m2 = want;
  res.size_ok = Math.abs(size.x - 0.140) < 1e-4 && Math.abs(size.y - 0.045) < 1e-4 && Math.abs(size.z - 0.005) < 1e-4;
  res.area_ok = Math.abs(area - want) / want < 0.01;
  res.pass = res.size_ok && res.area_ok;
  fs.unlinkSync(path.join(tmp, 't1.glb'));
} else { res.pass = false; }
const out = path.join(ROOT, 'results/23-glb/exp'); fs.mkdirSync(out, { recursive: true });
fs.writeFileSync(path.join(out, 't1.json'), JSON.stringify(res, null, 1));
console.log(JSON.stringify(res, null, 1));
