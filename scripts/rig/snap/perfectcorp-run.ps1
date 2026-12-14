# One run of Perfect Corp's glasses demo (makeupar.com) with a rendered head video as the camera.
# Usage (from the project folder):
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\rig\snap\perfectcorp-run.ps1 head-v1-dim dim
# Steps: close the r7 Chrome (port 9337), start it with the video, open the demo, accept cookies,
# click TRY-ON, wait, pick the frame "Howell", take 24 screenshots 1.5 s apart into
# results\rig\platforms\perfectcorp\<OUTNAME>\. Click positions were read from the front-light
# run's screenshots (01_open.png, 02_after_tryon_click.png) in a 1280x860 window.
param([Parameter(Mandatory = $true)][string]$Video, [Parameter(Mandatory = $true)][string]$OutName)
$ErrorActionPreference = 'Stop'
$env:RIG_PORT = '9337'
$env:RIG_NAME = 'snap'
Set-Location "E:\hare krishna\stratup\try-ON"
$out = "platforms/perfectcorp/$OutName"
try { node scripts\rig\session.js close } catch { }
node scripts\rig\session.js launch $Video
node scripts\rig\session.js nav "https://www.makeupar.com/business/showcase/online-service/eye-wear"
Start-Sleep -Seconds 4
node scripts\rig\session.js click 951 664
Start-Sleep -Seconds 1
node scripts\rig\session.js click 60 560
Start-Sleep -Seconds 7
node scripts\rig\session.js click 130 625
node scripts\rig\snap\shots.js 9337 $out 24 1500 f
