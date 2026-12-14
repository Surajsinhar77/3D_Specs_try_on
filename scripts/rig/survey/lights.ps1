# r5: run the products that worked in front light again with the dim, side and back videos.
# One Chrome (port 9335, profile work/chrome-rig/survey) per video; for each product: open it,
# click through to the try-on, and take 56 screenshots 0.8 s apart into
# results/rig/survey/<product>/<light>/. Progress is printed here and logged to
# logs/survey-lights.log; work/survey-lights.done is written at the end.
# Usage: powershell -NoProfile -File scripts\rig\survey\lights.ps1 [video ...]
param([string[]]$Videos = @('head-v1-dim', 'head-v1-side', 'head-v1-back'))

$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $PSScriptRoot))
Set-Location $root
$env:RIG_PORT = '9335'; $env:RIG_NAME = 'survey'
$log = Join-Path $root 'logs\survey-lights.log'
$done = Join-Path $root 'work\survey-lights.done'
if (Test-Path $done) { Remove-Item $done }

function Say($text) { $line = "$(Get-Date -Format 'HH:mm:ss') $text"; Write-Host $line; Add-Content -Path $log -Value $line }
function S { node scripts\rig\survey\survey.js @args 2>&1 | ForEach-Object { Say "  $_" } }
function FreeMB { [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024) }

foreach ($video in $Videos) {
  $light = $video -replace 'head-v1-', ''
  $free = FreeMB
  while ($free -lt 1500) { Say "free memory $free MB, under 1500: waiting 60 s"; Start-Sleep -Seconds 60; $free = FreeMB }
  Say "=== ${light}: launching Chrome (free memory $free MB)"
  node scripts\rig\session.js close 2>&1 | Out-Null
  Start-Sleep -Seconds 2
  S launch $video

  Say "--- $light fittingbox"
  S nav 'https://vto-demo-native-frame-carousel.fittingbox.com/'
  Start-Sleep -Seconds 4
  $hit = (node scripts\rig\survey\survey.js find 'I agree' 2>$null) -match 'BUTTON\s+"I agree"' | Select-Object -First 1
  if ($hit -match '\((\d+), (\d+)\)') { S burst "fittingbox/$light" 56 800 $Matches[1] $Matches[2] } else { Say '  fittingbox: I agree not found' }

  Say "--- $light deepar-shopar"
  S navburst 'https://www.shopar.ai/collection/glasses?product=64ef6a1267b04264b123ff80&mode=ar' "deepar-shopar/$light" 56 800

  Say "--- $light jeeliz"
  S nav 'https://jeeliz.com/'
  Start-Sleep -Seconds 4
  S burstclick 'TRY OUR LIVE DEMO NOW' 0 "jeeliz/$light" 56 800

  Say "--- $light acep-trylive"
  S nav 'https://demo-eyewear.trylive.com/'
  Start-Sleep -Seconds 3
  S burstclick 'TRY ON' 1 "acep-trylive/$light" 56 800

  Say "--- $light virtualtry"
  S nav 'https://www.virtualtry.shop/en/glasses_demo/'
  Start-Sleep -Seconds 4
  S burstclick 'Try on' 0 "virtualtry/$light" 56 800

  Say "--- $light glamar"
  S nav 'https://www.glamar.io/demo-store/eyewear'
  Start-Sleep -Seconds 4
  S burstclick 'Try on' 0 "glamar/$light" 56 800

  Say "--- $light webarrocks"
  S navburst 'https://webar.rocks/demos/face/demos/VTOGlasses/' "webarrocks/$light" 56 800

  Say "--- $light camweara"
  S nav 'https://camweara.com/camweara-demos/'
  Start-Sleep -Seconds 4
  S clicktext 'Reject' 0
  Start-Sleep -Seconds 1
  S burstclick 'Try Live' 2 "camweara/$light" 56 800

  Say "--- $light auglio"
  S nav 'https://auglio.com/en/demo-store/eyewear'
  Start-Sleep -Seconds 4
  S clicktext 'Allow all' 0
  Start-Sleep -Seconds 2
  S clicktext 'Virtual Try On' 0
  Start-Sleep -Seconds 25
  S burstclick 'I Agree' 0 "auglio/$light" 56 800

  node scripts\rig\session.js close 2>&1 | Out-Null
  Say "=== $light done"
}
Set-Content -Path $done -Value (Get-Date -Format 'HH:mm:ss')
Say 'ALL LIGHTS DONE'
