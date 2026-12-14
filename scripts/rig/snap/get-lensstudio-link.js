// Asks Snap's download service for the Lens Studio 5.25.2 Windows link from inside the open
// lensstudio.com/download page in the r7 Chrome (port 9337), the same request the page's
// button sends after the licence box is ticked, then opens a visible PowerShell window that
// runs get-lensstudio.ps1 with the link in the environment variable LS_URL.
// The signed link is never printed in full or written to a file.
// Usage: node get-lensstudio-link.js
'use strict';
const path = require('path');
const { spawn } = require('child_process');
const cdp = require('../cdp.js');

async function main() {
  const page = await cdp.openPage(9337);
  const expr = `(async () => {
    const box = document.querySelector('#_R_4q_-eula');
    if (!box || !box.checked) return 'BOX_NOT_TICKED';
    const r = await fetch('/_api/ls-download', { method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ eula: true, platform: 'WINDOWS', version: '5.25.2',
        locale: navigator.language || 'en-US', country: 'US' }) });
    if (!r.ok) return 'HTTP_' + r.status;
    return (await r.json()).url;
  })()`;
  const result = await page.send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
  const url = result.result && result.result.value;
  if (typeof url !== 'string' || !url.startsWith('https://')) {
    console.log('no link:', url);
    process.exit(1);
  }
  console.log('link received for', url.split('?')[0]);
  const ps1 = path.join(cdp.PROJECT, 'scripts', 'rig', 'snap', 'get-lensstudio.ps1');
  const command = `start "Lens Studio download (r7)" powershell -NoProfile -NoExit -ExecutionPolicy Bypass -File "${ps1}"`;
  const child = spawn('cmd.exe', ['/c', command], {
    cwd: cdp.PROJECT, env: { ...process.env, LS_URL: url }, detached: true,
    stdio: 'ignore', windowsVerbatimArguments: true });
  child.unref();
  console.log('download window started');
  process.exit(0);
}
main().catch((e) => { console.error('FAILED:', e.message); process.exit(1); });
