// Writes configs/products/<name>.json for the products measured after Fittingbox, from the
// steps r5 recorded (docs/research/r5-hands-on-every-product.md) and r7 (Perfect Corp).
// Run: node scripts\rig\measure\make_product_configs.js
'use strict';
const fs = require('fs');
const path = require('path');

const base = {
  video: 'head-v1-front', port: 9334, profile: 'measure-a', window: [1280, 860], waitAfterLoadMs: 4000,
  cpu: 1, network: null, recordS: 45, reference: true, referenceAfterGumMs: 3000,
  screencast: { quality: 80, maxWidth: 1280, maxHeight: 1280 },
};
const cookie = (texts) => ({ texts, timeoutS: 12, waitMs: 1500, optional: true });
const products = {
  auglio: { url: 'https://auglio.com/en/demo-store/eyewear',
    preClicks: [cookie(['Allow all', 'Allow All']), { texts: ['Virtual Try On', 'Virtual Try-On', 'Virtual try on', 'Try On', 'Try on'], timeoutS: 30, waitMs: 2000 }],
    start: { texts: ['I Agree', 'I agree'], timeoutS: 90 } },
  camweara: { url: 'https://camweara.com/camweara-demos/', preClicks: [cookie(['Reject', 'Reject All'])],
    start: { texts: ['Try Live'], index: 2, timeoutS: 30 } },   // the third card is Eyewear Try-On
  glamar: { url: 'https://www.glamar.io/demo-store/eyewear', preClicks: [cookie(['Reject', 'Reject All', 'Decline'])],
    start: { texts: ['Try on', 'Try On'], timeoutS: 30 } },
  shopar: { url: 'https://www.shopar.ai/collection/glasses?product=64ef6a1267b04264b123ff80&mode=ar', startOnLoad: true },
  jeeliz: { url: 'https://jeeliz.com/', start: { texts: ['TRY OUR LIVE DEMO NOW', 'Try our live demo now'], timeoutS: 30 } },
  webarrocks: { url: 'https://webar.rocks/demos/face/demos/VTOGlasses/', startOnLoad: true },
  virtualtry: { url: 'https://www.virtualtry.shop/en/glasses_demo/', start: { texts: ['Try on', 'Try On'], timeoutS: 30 } },
  trylive: { url: 'https://demo-eyewear.trylive.com/', start: { texts: ['TRY ON', 'Try on', 'Try On'], timeoutS: 30 } },
  warbyparker: { url: 'https://www.warbyparker.com/eyeglasses',
    preClicks: [cookie(['Accept', 'Accept All', 'Accept all cookies', 'Got it']), { texts: ['Try on', 'Try On'], timeoutS: 40, waitMs: 2500 },
      { selector: 'input[type=checkbox], label:has(input[type=checkbox])', timeoutS: 30, waitMs: 800 }],
    start: { texts: ["I'm ready", 'I’m ready', "I'M READY"], timeoutS: 30 } },
  perfectcorp: { url: 'https://www.makeupar.com/business/showcase/online-service/eye-wear',
    preClicks: [cookie(['Accept All Cookies'])], start: { texts: ['TRY-ON', 'Try-On', 'TRY ON', 'Try On'], timeoutS: 30 },
    postClicks: [{ texts: ['Howell'], timeoutS: 40, waitMs: 3000 }] },
};
const dir = path.join(__dirname, 'configs', 'products');
fs.mkdirSync(dir, { recursive: true });
for (const [name, p] of Object.entries(products)) {
  const cfg = { product: name, run: 'unnamed', ...base, ...p };
  fs.writeFileSync(path.join(dir, `${name}.json`), JSON.stringify(cfg, null, 1));
}
console.log(`wrote ${Object.keys(products).length} configs to ${dir}`);
