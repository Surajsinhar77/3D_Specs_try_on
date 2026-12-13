import * as THREE from 'three';

/**
 * Invisible head that writes depth only, so temple arms behind the head are hidden.
 * Same local space as the glasses (origin = nose bridge, units = eye span).
 * Its half-width (0.7) is just inside the hinge position (FRAME_WIDTH / 2 = 0.75),
 * so the temples are never hidden in a frontal pose.
 */
export function createHeadOccluder(): { occluder: THREE.Mesh; wireframe: THREE.Mesh } {
  const geometry = new THREE.SphereGeometry(1, 32, 20);

  const occluder = new THREE.Mesh(
    geometry,
    new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: true }),
  );
  occluder.name = 'head-occluder';
  occluder.renderOrder = -1; // draw first so it fills the depth buffer
  occluder.scale.set(0.7, 1.15, 1.05);
  occluder.position.set(0, 0.25, -1.1);

  const wireframe = new THREE.Mesh(
    geometry,
    new THREE.MeshBasicMaterial({ color: 0x00ff88, wireframe: true, transparent: true, opacity: 0.35 }),
  );
  wireframe.name = 'head-occluder-debug';
  wireframe.scale.copy(occluder.scale);
  wireframe.position.copy(occluder.position);
  wireframe.visible = false;

  return { occluder, wireframe };
}
