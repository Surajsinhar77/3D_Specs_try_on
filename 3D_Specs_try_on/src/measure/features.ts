/**
 * Facial measurements defined on the MediaPipe 478-point face mesh.
 * Indices follow MediaPipe's convention: "right" means the subject's right (left side of the raw image).
 *
 * `kind` sets the landmark-placement uncertainty prior used in the error estimate:
 *  - sharp:    well-defined points (eye corners, iris centres, mouth corners)
 *  - contour:  points on soft outlines (cheeks, chin, nasal wings, nasion)
 *  - soft:     small soft-tissue spans (lip heights)
 *  - meshTop:  uses landmark #10 (top of the mesh) as a stand-in for the hairline
 * These priors are model estimates and have not been validated against callipers yet.
 */
export type FeatureKind = 'sharp' | 'contour' | 'soft' | 'meshTop';

export interface FeatureDef {
  id: string;
  label: string;
  a: number;
  b: number;
  kind: FeatureKind;
  note?: string;
}

export const LANDMARK_SIGMA_MM: Record<FeatureKind, number> = {
  sharp: 0.8,
  contour: 1.5,
  soft: 1.0,
  meshTop: 6,
};

export const FEATURES: FeatureDef[] = [
  { id: 'faceWidth', label: 'Total face width', a: 234, b: 454, kind: 'contour', note: 'Cheek contour, near the cheekbones' },
  {
    id: 'faceHeight',
    label: 'Total face height',
    a: 10,
    b: 152,
    kind: 'meshTop',
    note: 'Upper forehead (mesh top, usually below the hairline) to chin',
  },
  { id: 'faceHeightNasion', label: 'Face height (nasion to chin)', a: 168, b: 152, kind: 'contour' },
  { id: 'foreheadWidth', label: 'Forehead width', a: 54, b: 284, kind: 'contour', note: 'Upper-forehead mesh edges' },
  {
    id: 'foreheadHeight',
    label: 'Forehead height',
    a: 10,
    b: 9,
    kind: 'meshTop',
    note: 'Mesh top to between the brows; hairline not detected',
  },
  { id: 'leftEyeWidth', label: 'Left eye width', a: 362, b: 263, kind: 'sharp' },
  { id: 'rightEyeWidth', label: 'Right eye width', a: 33, b: 133, kind: 'sharp' },
  { id: 'pd', label: 'Distance between eyes (PD)', a: 468, b: 473, kind: 'sharp', note: 'Iris centre to iris centre' },
  { id: 'innerCanthal', label: 'Inner eye-corner distance', a: 133, b: 362, kind: 'sharp' },
  { id: 'noseWidth', label: 'Nose width', a: 64, b: 294, kind: 'contour', note: 'Nasal wings (alae)' },
  { id: 'noseLength', label: 'Nose length', a: 168, b: 2, kind: 'contour', note: 'Nasion to base of the nose' },
  { id: 'lipWidth', label: 'Lip width', a: 61, b: 291, kind: 'sharp' },
  { id: 'upperLip', label: 'Upper lip height', a: 0, b: 13, kind: 'soft' },
  { id: 'lowerLip', label: 'Lower lip height', a: 14, b: 17, kind: 'soft' },
  { id: 'chinHeight', label: 'Chin height', a: 17, b: 152, kind: 'contour', note: 'Lower lip to chin' },
];

/** Measurements the brief asks for that a frontal webcam plus this face mesh cannot provide. */
export const UNAVAILABLE: Array<{ id: string; label: string; reason: string }> = [
  {
    id: 'pupil',
    label: 'Pupil diameter',
    reason: 'The model tracks the iris, not the pupil. Pupil size also changes with light (2–8 mm) and is rarely resolvable on a webcam.',
  },
  { id: 'earHeight', label: 'Ear height', reason: 'Ears are not part of the face mesh and are usually hidden by hair or the head turn.' },
  { id: 'earWidth', label: 'Ear width', reason: 'Ears are not part of the face mesh; needs a side-profile capture and an ear model.' },
];
