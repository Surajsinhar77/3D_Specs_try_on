# Installs Lens Studio 5.25.2 (Inno Setup installer) into work\tools\LensStudio\ on E:, for
# the current user only, without Start-menu or desktop icons. Inno Setup's own progress
# window shows (/SILENT, not /VERYSILENT). Logs:
#   logs\r7-lensstudio-install.log        (this script; ends with "RESULT ...")
#   logs\r7-lensstudio-setup-detail.log   (Inno Setup's own log)
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File scripts\rig\snap\install-lensstudio.ps1
$ErrorActionPreference = 'Stop'
$project = "E:\hare krishna\stratup\try-ON"
$setup = Join-Path $project "work\downloads\lensstudio\Lens_Studio_5.25.2_win_setup.exe"
$target = Join-Path $project "work\tools\LensStudio"
$log = Join-Path $project "logs\r7-lensstudio-install.log"
$detail = Join-Path $project "logs\r7-lensstudio-setup-detail.log"
$tmp = Join-Path $project "work\tmp\r7-setup"
function Write-Log([string]$text) {
  $line = (Get-Date -Format "yyyy-MM-dd HH:mm:ss") + " " + $text
  Write-Host $line
  Add-Content -Encoding utf8 -Path $log -Value $line
}
try {
  New-Item -ItemType Directory -Force $target, $tmp | Out-Null
  # The installer unpacks its helper files into TEMP; keep that inside the project (rule 21).
  $env:TEMP = $tmp
  $env:TMP = $tmp
  Write-Log ("free on E: {0:N1} GB; free memory {1:N0} MB" -f ((Get-PSDrive E).Free / 1GB), ((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024))
  $arguments = @('/SILENT', '/SUPPRESSMSGBOXES', '/NORESTART', '/CURRENTUSER', '/NOICONS', '/TASKS=""',
    ('/DIR="' + $target + '"'), ('/LOG="' + $detail + '"'))
  Write-Log ("start: setup " + ($arguments -join ' '))
  $p = Start-Process -FilePath $setup -ArgumentList $arguments -PassThru
  if (-not $p.WaitForExit(1500000)) { throw "setup still running after 25 minutes" }
  Write-Log ("setup exit code: " + $p.ExitCode)
  $exe = Get-ChildItem -Path $target -Recurse -Filter "Lens Studio.exe" -ErrorAction SilentlyContinue | Select-Object -First 1
  if (-not $exe) { $exe = Get-ChildItem -Path $target -Recurse -Filter "*.exe" -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'Lens' } | Select-Object -First 1 }
  $size = (Get-ChildItem -Path $target -Recurse -File -ErrorAction SilentlyContinue | Measure-Object -Property Length -Sum).Sum
  Write-Log ("installed folder size: {0:N0} bytes; program: {1}" -f $size, $(if ($exe) { $exe.FullName } else { 'not found' }))
  if ($p.ExitCode -ne 0) { throw "setup failed" }
  Write-Log "RESULT OK"
} catch {
  Write-Log ("RESULT FAILED: " + $_.Exception.Message)
}
