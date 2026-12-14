// Open one page in a visible Chrome for a few seconds and print its errors and a status
// expression (r17 debugging tool).
// Usage: node scripts\proto\probe-page.js URL [SECONDS=8] [EXPRESSION]
'use strict';
const cdp = require('../rig/cdp.js');

async function main() {
  const [url, secs = '8', expr = 'JSON.stringify({ rig: window.rigStatus || null, proto: window.proto ? { status: window.proto.status, error: window.proto.error, frames: window.proto.frames } : null, check: window.checkResult ? "set" : null, statusText: (document.getElementById("status") || {}).textContent })'] = process.argv.slice(2);
  const chrome = await cdp.launch({ name: 'proto-probe', port: 9339, width: 900, height: 700 });
  try {
    const page = await cdp.openPage(chrome.port);
    page.on('Runtime.exceptionThrown', (p) => console.log('EXCEPTION', p.exceptionDetails.exception?.description || p.exceptionDetails.text));
    page.on('Runtime.consoleAPICalled', (p) => { if (p.type === 'error' || p.type === 'warning') console.log(`console.${p.type}`, p.args.map((a) => a.value ?? a.description).join(' ')); });
    await page.send('Log.enable');
    page.on('Log.entryAdded', (p) => { if (p.entry.level === 'error') console.log('LOG', p.entry.text, p.entry.url || ''); });
    await cdp.navigate(page, url);
    await cdp.sleep(Number(secs) * 1000);
    console.log('STATUS', await page.eval(expr));
    page.close();
  } finally {
    await cdp.close(chrome);
  }
}
main().catch((e) => { console.log(`FAILED: ${e.message}`); process.exit(1); });
