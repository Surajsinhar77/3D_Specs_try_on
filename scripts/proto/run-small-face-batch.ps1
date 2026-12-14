# r20 (2026-12-11), way 3: run a list of check-small-face runs (run-small-face.js) one after another,
# in a visible window. A list line holds the arguments of run-small-face.js; # lines are skipped.
# Before each run the free memory is read; under 1.5 GB it waits (up to 3 minutes).
# Usage (from the project folder; the prototype server must be running):
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\proto\run-small-face-batch.ps1 -List scripts\proto\lists\small-face.txt
# Log: logs\proto-small-face-batch-<list>-<time>.log; when done: results\proto\warmup\checks\batch-done-<list>.txt
param([Parameter(Mandatory = $true)][string]$List)
$project = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
Set-Location $project
$name = [System.IO.Path]::GetFileNameWithoutExtension($List)
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$log = Join-Path $project "logs\proto-small-face-batch-$name-$stamp.log"
$doneDir = Join-Path $project 'results\proto\warmup\checks'
New-Item -ItemType Directory -Force -Path $doneDir | Out-Null
$done = Join-Path $doneDir "batch-done-$name.txt"
if (Test-Path -LiteralPath $done) { Remove-Item -LiteralPath $done }
function Write-Line([string]$text) {
    $line = "{0} {1}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $text
    Write-Host $line
    Add-Content -LiteralPath $log -Value $line -Encoding UTF8
}
function Get-FreeMB { [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024) }
$runs = Get-Content -LiteralPath $List | Where-Object { $_.Trim() -and -not $_.Trim().StartsWith('#') }
Write-Line "list $List : $($runs.Count) runs; log $log"
$k = 0
foreach ($line in $runs) {
    $k++
    $argsList = $line.Trim() -split '\s+'
    $free = Get-FreeMB
    $waited = 0
    while ($free -lt 1536 -and $waited -lt 180) { Write-Line "[$k] free memory $free MB: waiting"; Start-Sleep -Seconds 10; $waited += 10; $free = Get-FreeMB }
    Write-Line "[$k/$($runs.Count)] start ($line; free memory $free MB)"
    $out = & 'C:\Program Files\nodejs\node.exe' scripts\proto\run-small-face.js @argsList 2>&1
    Write-Line "[$k/$($runs.Count)] exit $LASTEXITCODE : $(($out | Select-Object -Last 2) -join ' | ')"
}
Write-Line "list $name finished"
Set-Content -LiteralPath $done -Value "finished $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" -Encoding UTF8
