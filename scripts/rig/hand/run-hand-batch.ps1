# r15: runs a list of hand runs one after the other: for each line, measure.js (records, with
# resultsRoot=hand) then analyze_hand.py (analyses). One log line per step in
# logs\r15-batch-<list>-<time>.log. Copied from scripts\rig\measure\run-batch.ps1 (r6).
#
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File "...\scripts\rig\hand\run-hand-batch.ps1" LISTFILE
# LISTFILE lines:  CONFIG.json key=value key=value ...   (CONFIG in scripts\rig\measure\configs)
#   blank lines and lines starting with # are skipped. "run=NAME" is required on each line.
param([Parameter(Mandatory = $true)][string]$List)
$ErrorActionPreference = 'Continue'
$handDir = $PSScriptRoot
$measure = Join-Path (Split-Path -Parent $handDir) 'measure'
$project = Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $handDir))
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$listName = [IO.Path]::GetFileNameWithoutExtension($List)
$log = Join-Path $project "logs\r15-batch-$listName-$stamp.log"
$env:TEMP = Join-Path $project 'work\chrome-rig\batch-tmp'; $env:TMP = $env:TEMP
New-Item -ItemType Directory -Force -Path $env:TEMP | Out-Null
$host.UI.RawUI.WindowTitle = "r15 hand runs: $listName"

function Write-Line($text) {
    $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $text"
    Write-Host $line
    Add-Content -Path $log -Value $line -Encoding UTF8
}

$lines = Get-Content $List | Where-Object { $_.Trim() -ne '' -and -not $_.Trim().StartsWith('#') }
Write-Line "batch $listName : $($lines.Count) runs; log $log"
$i = 0
foreach ($line in $lines) {
    $i++
    $parts = $line.Trim() -split '\s+'
    $config = Join-Path $measure ("configs\" + $parts[0])
    $overrides = @($parts | Select-Object -Skip 1) + @('resultsRoot=hand')
    $cfg = Get-Content $config -Raw | ConvertFrom-Json
    $product = $cfg.product; $run = $null
    foreach ($o in $overrides) {
        if ($o.StartsWith('run=')) { $run = $o.Substring(4) }
        if ($o.StartsWith('product=')) { $product = $o.Substring(8) }
    }
    $freeMb = [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024)
    Write-Line "[$i/$($lines.Count)] $product/$run : recording (free memory $freeMb MB)"
    & 'C:\Program Files\nodejs\node.exe' (Join-Path $measure 'measure.js') $config @overrides 2>&1 | ForEach-Object { Write-Host "   $_" }
    $code = $LASTEXITCODE
    Write-Line "[$i/$($lines.Count)] $product/$run : recording ended, exit $code"
    if ($code -ne 0) { Write-Line "[$i/$($lines.Count)] $product/$run : FAILED recording; analysis skipped"; continue }
    $out = & 'C:\Python313\python.exe' (Join-Path $handDir 'analyze_hand.py') $product $run 2>&1
    $code = $LASTEXITCODE
    $out | Select-Object -Last 12 | ForEach-Object { Write-Host "   $_" }
    $verdict = $out | Where-Object { "$_" -like 'verdicts:*' -or "$_" -like 'NOT *' } | Select-Object -Last 1
    Write-Line "[$i/$($lines.Count)] $product/$run : analysis exit $code; $verdict"
}
Write-Line "batch $listName : done"
