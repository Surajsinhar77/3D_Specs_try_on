# Analyses recorded runs again (no recording), one log line per run in
# logs\r6-reanalyze-<time>.log. Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File reanalyze.ps1 PRODUCT RUN [RUN ...]
param([Parameter(Mandatory = $true)][string]$Product, [Parameter(ValueFromRemainingArguments = $true)][string[]]$Runs)
$measure = $PSScriptRoot
$project = Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $measure))
$log = Join-Path $project ("logs\r6-reanalyze-" + (Get-Date -Format 'yyyyMMdd-HHmmss') + ".log")
$host.UI.RawUI.WindowTitle = "r6 analysing again: $Product"
function Write-Line($text) {
    $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $text"
    Write-Host $line
    Add-Content -Path $log -Value $line -Encoding UTF8
}
Write-Line "reanalyse $Product : $($Runs.Count) runs"
$i = 0
Push-Location $measure
foreach ($run in $Runs) {
    $i++
    Write-Line "[$i/$($Runs.Count)] $Product/$run : analysing"
    & 'C:\Python313\python.exe' (Join-Path $measure 'analyze_run.py') $Product $run 2>&1 | Select-Object -Last 12 | ForEach-Object { Write-Host "   $_" }
    Write-Line "[$i/$($Runs.Count)] $Product/$run : exit $LASTEXITCODE"
}
Pop-Location
Write-Line "reanalyse $Product : done"
