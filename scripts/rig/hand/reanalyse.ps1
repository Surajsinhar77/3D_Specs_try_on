# r15: analyses recorded hand runs again with the current analyze_hand.py, one after the other,
# in a visible window; one log line per run in logs\r15-reanalyse-<time>.log.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File reanalyse.ps1 PRODUCT/RUN [PRODUCT/RUN ...]
$handDir = $PSScriptRoot
$project = Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $handDir))
$log = Join-Path $project ("logs\r15-reanalyse-" + (Get-Date -Format 'yyyyMMdd-HHmmss') + ".log")
$host.UI.RawUI.WindowTitle = 'r15 re-analysis'
function Write-Line($text) {
    $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $text"
    Write-Host $line
    Add-Content -Path $log -Value $line -Encoding UTF8
}
Write-Line "re-analysis of $($args.Count) runs; log $log"
foreach ($pr in $args) {
    $product, $run = $pr -split '/'
    $out = & 'C:\Python313\python.exe' (Join-Path $handDir 'analyze_hand.py') $product $run 2>&1
    $verdict = $out | Where-Object { "$_" -like 'verdicts:*' -or "$_" -like 'NOT *' } | Select-Object -Last 1
    Write-Line "$pr : exit $LASTEXITCODE; $verdict"
}
Write-Line "re-analysis done"
