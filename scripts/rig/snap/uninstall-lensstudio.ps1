# Uninstalls Lens Studio with its own uninstaller (progress window shows: /SILENT), then
# checks what is left: the install folder, the Start-menu folder, the two registry keys.
# Lens Studio was installed in administrator mode, so Windows may ask the owner to allow
# the uninstaller (User Account Control). This script does not answer that prompt.
# Log: logs\r7-lensstudio-uninstall.log, ending with "RESULT ...".
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File scripts\rig\snap\uninstall-lensstudio.ps1
$ErrorActionPreference = 'Stop'
$project = "E:\hare krishna\stratup\try-ON"
$dir = Join-Path $project "work\tools\LensStudio"
$log = Join-Path $project "logs\r7-lensstudio-uninstall.log"
function Write-Log([string]$t) { $l = (Get-Date -Format "yyyy-MM-dd HH:mm:ss") + " " + $t; Write-Host $l; Add-Content -Encoding utf8 -Path $log -Value $l }
try {
  if (Get-Process -Name "Lens Studio" -ErrorAction SilentlyContinue) { throw "Lens Studio is still running" }
  $un = Join-Path $dir "unins000.exe"
  if (-not (Test-Path $un)) { throw "no uninstaller at $un" }
  Write-Log "start: $un /SILENT /SUPPRESSMSGBOXES /NORESTART (Windows may ask the owner to allow it)"
  $p = Start-Process -FilePath $un -ArgumentList '/SILENT', '/SUPPRESSMSGBOXES', '/NORESTART' -PassThru
  if (-not $p.WaitForExit(1500000)) { throw "uninstaller still running after 25 minutes" }
  # unins000.exe hands over to a copy of itself and may return early: wait for that copy too.
  for ($i = 0; $i -lt 120; $i++) {
    $left = Get-Process | Where-Object { $_.ProcessName -match '^_iu|unins000' }
    if (-not $left) { break }
    Start-Sleep -Seconds 5
  }
  Write-Log ("uninstaller exit code: " + $p.ExitCode)
  $files = Get-ChildItem $dir -Recurse -File -ErrorAction SilentlyContinue
  Write-Log ("install folder: exists={0}; files left={1}; bytes={2}" -f (Test-Path $dir), $files.Count, (($files | Measure-Object Length -Sum).Sum))
  Write-Log ("Start-menu folder C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Snap Inc exists: " + (Test-Path "C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Snap Inc"))
  Write-Log ("HKLM uninstall key exists: " + (Test-Path "HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\{B954B84D-3FAE-41AD-820F-4BDAC71A17FB}_is1"))
  New-PSDrive -Name HKCR -PSProvider Registry -Root HKEY_CLASSES_ROOT -ErrorAction SilentlyContinue | Out-Null
  Write-Log ("HKCR\LensStudio exists: " + (Test-Path "HKCR:\LensStudio"))
  Write-Log "RESULT DONE"
} catch {
  Write-Log ("RESULT FAILED: " + $_.Exception.Message)
}
