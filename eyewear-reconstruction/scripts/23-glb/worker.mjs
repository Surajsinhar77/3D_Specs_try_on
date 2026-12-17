// CONSUMER (worker thread, research/23-glb.md 8): takes one job {record, choices}, builds the model (builder), validates it,
// exports the GLB, reads it back, and returns {product_id, bytes, report, validation, readback} to the writer.
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { parentPort } from 'node:worker_threads';
import { FrameModelBuilder } from './frame_builder.mjs';
import { validate } from './validator.mjs';
import { exportGlb, readBack } from './glb_writer.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const THREE_DIR = path.resolve(HERE, '../../../3D_Specs_try_on/node_modules/three');
const url = (p) => pathToFileURL(p).href;
const THREE = await import(url(path.join(THREE_DIR, 'build/three.module.js')));
const { GLTFExporter } = await import(url(path.join(THREE_DIR, 'examples/jsm/exporters/GLTFExporter.js')));
const { GLTFLoader } = await import(url(path.join(THREE_DIR, 'examples/jsm/loaders/GLTFLoader.js')));

parentPort.on('message', async (job) => {
  if (job === null) { process.exit(0); }
  const pid = job.record.identity.product_id;
  try {
    const built = new FrameModelBuilder(THREE, job.record, job.choices).addFront().addLenses().addHinges().addTemples(job.profiles, job.fits)
      .addHingeHousings().addArmMarks(job.presets).addNosePads().addPrint(job.prints).addLogo(job.logos).addFold().build();
    const validation = validate(THREE, built, job.record);
    const bytes = await exportGlb(THREE, GLTFExporter, built.group);
    const readback = await readBack(THREE, GLTFLoader, bytes);
    parentPort.postMessage({ product_id: pid, ok: true, bytes, report: built.report, validation, readback }, [bytes]);
  } catch (e) {
    parentPort.postMessage({ product_id: pid, ok: false, error: String(e && e.stack || e) });
  }
});
