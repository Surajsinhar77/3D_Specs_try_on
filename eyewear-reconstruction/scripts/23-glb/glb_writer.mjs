// OUTPUT: GLB bytes from a scene with the installed three.js GLTFExporter (READ ONLY, 3D_Specs_try_on/node_modules).
// The exporter is made for browsers and needs FileReader: a minimal stand-in (tested in T1) is installed once.
export function installFileReader() {
  if (globalThis.FileReader) return;
  globalThis.FileReader = class {
    readAsArrayBuffer(b) { b.arrayBuffer().then((x) => { this.result = x; this.onloadend?.(); this.onload?.(); }); }
    readAsDataURL(b) { b.arrayBuffer().then((x) => { this.result = 'data:application/octet-stream;base64,' + Buffer.from(x).toString('base64'); this.onloadend?.(); this.onload?.(); }); }
  };
}

export function exportGlb(THREE, GLTFExporter, group) {
  installFileReader();
  const scene = new THREE.Scene(); scene.add(group);
  return new Promise((resolve, reject) => new GLTFExporter().parse(scene, resolve, reject, { binary: true }));
}

/** Round trip: parse the bytes back with GLTFLoader and return the bounding box size in mm and the mesh names. */
export async function readBack(THREE, GLTFLoader, bytes) {
  const gltf = await new Promise((resolve, reject) => new GLTFLoader().parse(bytes, '', resolve, reject));
  const box = new THREE.Box3().setFromObject(gltf.scene), s = box.getSize(new THREE.Vector3());
  const names = []; let extras = 0, tris = 0;
  gltf.scene.traverse((o) => {
    if (o.isMesh) { names.push(o.name); if (o.userData?.labels) extras++; tris += (o.geometry.index ? o.geometry.index.count : o.geometry.attributes.position.count) / 3; }
  });
  return { size_mm: [s.x * 1000, s.y * 1000, s.z * 1000].map((v) => +v.toFixed(3)), names: names.sort(), meshes_with_labels: extras, triangles: tris };
}
