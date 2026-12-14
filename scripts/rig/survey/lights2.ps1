# r5, second pass of the other-light runs: Fittingbox, Auglio, Camweara (dim, side, back) and
# Perfect Corp's makeupar.com demo (dim, side), which the first pass (lights.ps1) missed or r7 did
# not run. Same layout: results/rig/survey/<product>/<light>/; log logs/survey-lights2.log;
# work/survey-lights2.done at the end.
param([string[]]$Videos = @('head-v1-dim', 'head-v1-side', 'head-v1-back'))

$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $PSScriptRoot))
Set-Location $root
$env:RIG_PORT = '9335'; $env:RIG_NAME = 'survey'
$log = Join-Path $root 'logs\survey-lights2.log'
$done = Join-Path $root 'work\survey-lights2.done'
if (Test-Path $done) { Remove-Item $done }

function Say($text) { $line = "$(Get-Date -Format 'HH:mm:ss') $text"; Write-Host $line; Add-Content -Path $log -Value $line }
function S { node scripts\rig\survey\survey.js @args 2>&1 | ForEach-Object { Say "  $_" } }
function FreeMB { [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024) }
# Centre of the first element matching a CSS selector in the top page, as "X Y", or nothing.
function CenterOf($selector) {
  $expr = "(() => { const e = document.querySelector('$selector'); if (!e) return ''; const r = e.getBoundingClientRect(); return Math.round(r.x + r.width / 2) + ' ' + Math.round(r.y + r.height / 2); })()"
  $out = node scripts\rig\session.js eval $expr 2>$null
  return ($out -join '').Trim('"')
}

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
  $xy = $null
  for ($k = 0; $k -lt 6 -and -not $xy; $k++) {
    Start-Sleep -Seconds 3
    $hit = (node scripts\rig\survey\survey.js find 'I agree' 2>$null) -match 'BUTTON\s+"I agree"' | Select-Object -First 1
    if ($hit -match '\((\d+), (\d+)\)') { $xy = @($Matches[1], $Matches[2]) }
  }
  if ($xy) { S burst "fittingbox/$light" 56 800 $xy[0] $xy[1] } else { Say '  fittingbox: I agree not found after 18 s' }

  Say "--- $light auglio"
  S nav 'https://auglio.com/en/demo-store/eyewear'
  Start-Sleep -Seconds 4
  S clicktext 'Allow all' 0
  Start-Sleep -Seconds 2
  S clicktext 'Virtual Try On' 0
  $xy = ''
  for ($k = 0; $k -lt 10 -and -not $xy; $k++) { Start-Sleep -Seconds 3; $xy = CenterOf '.auglio-gdpr_offset_container_buttons_accept-button' ; if ($xy -match '^0 0$') { $xy = '' } }
  if ($xy) { $p = $xy -split ' '; S burst "auglio/$light" 56 800 $p[0] $p[1] } else { Say '  auglio: consent button not seen in 30 s' }

  Say "--- $light camweara"
  S nav 'https://camweara.com/camweara-demos/'
  Start-Sleep -Seconds 4
  S clicktext 'Reject' 0
  Start-Sleep -Seconds 1
  S burstclick 'Try Live' 2 "camweara/$light" 56 800

  if ($light -ne 'back') {
    Say "--- $light perfectcorp (makeupar.com)"
    S nav 'https://www.makeupar.com/business/showcase/online-service/eye-wear'
    Start-Sleep -Seconds 4
    S clicktext 'Accept All Cookies' 0
    Start-Sleep -Seconds 1
    S clicktext 'TRY-ON' 0
    Start-Sleep -Seconds 8
    S burstclick 'Howell' 0 "perfectcorp/$light" 45 800
  }

  node scripts\rig\session.js close 2>&1 | Out-Null
  Say "=== $light done"
}
Set-Content -Path $done -Value (Get-Date -Format 'HH:mm:ss')
Say 'ALL LIGHTS (SECOND PASS) DONE'
