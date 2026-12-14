# Starts Lens Studio from work\tools\LensStudio with TEMP and TMP inside the project
# (work\tmp\lensstudio), as the owner's rule 21 asks. Writes the start time to
# work\busy\r7-heavy.txt and to logs\r7-lensstudio-run.log, and the process id.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File scripts\rig\snap\start-lensstudio.ps1
$ErrorActionPreference = 'Stop'
$project = "E:\hare krishna\stratup\try-ON"
$exe = Join-Path $project "work\tools\LensStudio\Lens Studio.exe"
$tmp = Join-Path $project "work\tmp\lensstudio"
$log = Join-Path $project "logs\r7-lensstudio-run.log"
New-Item -ItemType Directory -Force $tmp | Out-Null
$env:TEMP = $tmp
$env:TMP = $tmp
$start = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
Set-Content -Encoding utf8 -Path (Join-Path $project "work\busy\r7-heavy.txt") -Value "r7: Lens Studio running, started $start"
$free = [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024)
$p = Start-Process -FilePath $exe -WorkingDirectory (Split-Path $exe) -PassThru
Add-Content -Encoding utf8 -Path $log -Value "$start start: Lens Studio pid $($p.Id), TEMP=$tmp, free memory before $free MB"
Write-Host "$start Lens Studio pid $($p.Id)"
