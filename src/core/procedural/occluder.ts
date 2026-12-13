import * as THREE from 'three';

/**
 * Invisible head that writes depth only, so temple arms behind the head are hidden.
 * Same local space as the glasses (origin = nose bridge, units = eye span).
 * Because it is an ellipsoid centred well behind the face, it is narrow near the hinges
 * (z ≈ 0) and widest around the ears. The outward-splayed temples (see TEMPLE_SPLAY_DEG) stay just
 * outside it in a frontal pose, and the far temple disappears behind it when the head turns.
 */
export function createHeadOccluder(): { occluder: THREE.Mesh; wireframe: THREE.Mesh } {
  const geometry = new THREE.SphereGeometry(1, 32, 20);

  const occluder = new THREE.Mesh(
    geometry,
    new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: true }),
  );
  occluder.name = 'head-occluder';
  occluder.renderOrder = -1; // draw first so it fills the depth buffer
  occluder.scale.set(0.82, 1.15, 1.05);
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
