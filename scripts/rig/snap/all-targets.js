// Lists every target Chrome knows (including ones /json/list hides), through the browser
// endpoint, to see what happened to a tab. Usage: node all-targets.js [PORT]   (default 9337)
'use strict';
const cdp = require('../cdp.js');

async function main() {
  const port = Number(process.argv[2] || 9337);
  const version = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json();
  const browser = await cdp.connect(version.webSocketDebuggerUrl);
  const result = await browser.send('Target.getTargets');
  for (const t of result.targetInfos) {
    console.log(`${t.type}\t${t.attached ? 'attached' : '-'}\t${t.url}\t${t.title}`);
  }
  process.exit(0);
}
main().catch((e) => { console.error('FAILED:', e.message); process.exit(1); });
