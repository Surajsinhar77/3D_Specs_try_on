// The head scan as a three.js object, shared by the rig's pages.
// three.js r160 comes from NEXA-3 (served read only under /gl/ by server.js).
import * as THREE from 'three';
import { GLTFLoader } from '/gl/vendor/GLTFLoader.js';

export { THREE };

// Loads the Lee Perry-Smith scan with its colour, shine and surface-detail maps, set up as
// in the three.js "decals" example. Returns the mesh with no transform, in scan units:
// the face looks toward +z, +y is up, +x is the subject's left.
export async function loadHead() {
  const gltf = await new GLTFLoader().loadAsync('/model/LeePerrySmith.glb');
  let mesh = null;
  gltf.scene.traverse((o) => { if (o.isMesh && !mesh) mesh = o; });
  const loader = new THREE.TextureLoader();
  const [map, specularMap, normalMap] = await Promise.all([
    loader.loadAsync('/model/Map-COL.jpg'),
    loader.loadAsync('/model/Map-SPEC.jpg'),
    loader.loadAsync('/model/Infinite-Level_02_Tangent_SmoothUV.jpg'),
  ]);
  map.colorSpace = THREE.SRGBColorSpace;
  mesh.material = new THREE.MeshPhongMaterial({
    specular: 0x111111, map, specularMap, normalMap, shininess: 25,
  });
  mesh.removeFromParent();
  mesh.position.set(0, 0, 0);
  mesh.quaternion.identity();
  mesh.scale.set(1, 1, 1);
  mesh.updateMatrixWorld(true);
  return mesh;
}

// Lights of the three.js decals example: soft fill plus two coloured key lights.
export function exampleLights() {
  const group = new THREE.Group();
  group.add(new THREE.AmbientLight(0x666666, 3));
  const key = new THREE.DirectionalLight(0xffddcc, 3);
  key.position.set(1, 0.75, 0.5);
  const fill = new THREE.DirectionalLight(0xccccff, 3);
  fill.position.set(-1, 0.75, -0.5);
  group.add(key, fill);
  return group;
}

export function createRenderer(width, height) {
  const renderer = new THREE.WebGLRenderer({
    antialias: true, alpha: true, preserveDrawingBuffer: true,
  });
  renderer.setPixelRatio(1);
  renderer.setSize(width, height, false);
  renderer.setClearColor(0x000000, 0);
  return renderer;
}

export async function postFile(relativePath, blobOrText) {
  const answer = await fetch(`/save?path=${encodeURIComponent(relativePath)}`, {
    method: 'POST', body: blobOrText,
  });
  if (!answer.ok) throw new Error(`save ${relativePath}: HTTP ${answer.status}`);
}

export function canvasToPng(canvas) {
  return new Promise((resolve) => canvas.toBlob(resolve, 'image/png'));
}
