# r19 (2026-12-11): run a list of shop page test runs (run-preload-test.js) one after another, each
# followed by its numbers (analyze_preload.py); at the end the medians of the whole list.
# Meant for a visible window. Based on run-tests.ps1 (r17, r18).
#
# Usage (from the project folder; the prototype server must be running):
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\proto\run-preload-batch.ps1 -List scripts\proto\lists\preload-judged.txt
# A list file has one run per line: the arguments of run-preload-test.js; lines starting with # are
# skipped. Before each run the free memory is read; under 1.5 GB it waits (up to 3 minutes).
# Log: logs\proto-preload-<list>-<time>.log. When the list is done it writes
# results\proto\preload\batch-done-<list>.txt (for the one waiter).
# r20: -Dir warmup reads and writes results\proto\warmup (pass rdir=warmup in each list line too)
param([Parameter(Mandatory = $true)][string]$List, [string]$Dir = 'preload')

$project = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
Set-Location $project
$name = [System.IO.Path]::GetFileNameWithoutExtension($List)
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$log = Join-Path $project "logs\proto-preload-$name-$stamp.log"
$done = Join-Path $project "results\proto\$Dir\batch-done-$name.txt"
New-Item -ItemType Directory -Force -Path (Join-Path $project "results\proto\$Dir") | Out-Null
if (Test-Path -LiteralPath $done) { Remove-Item -LiteralPath $done }
function Write-Line([string]$text) {
    $line = "{0} {1}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $text
    Write-Host $line
    Add-Content -LiteralPath $log -Value $line -Encoding UTF8
}
function Get-FreeMB { [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024) }
function Get-TopCpu {
    $a = @{}; Get-Process | ForEach-Object { $a[$_.Id] = $_.CPU }
    Start-Sleep -Seconds 3
    $rows = Get-Process | ForEach-Object {
        $before = $a[$_.Id]
        if ($null -ne $before -and $null -ne $_.CPU) { [pscustomobject]@{ Name = $_.Name; S = [math]::Round($_.CPU - $before, 2) } }
    }
    ($rows | Sort-Object S -Descending | Select-Object -First 5 | ForEach-Object { "$($_.Name) $($_.S) s" }) -join ', '
}

$runs = Get-Content -LiteralPath $List | Where-Object { $_.Trim() -and -not $_.Trim().StartsWith('#') }
Write-Line "list $List : $($runs.Count) runs; log $log"
$k = 0
foreach ($line in $runs) {
    $k++
    $argsList = $line.Trim() -split '\s+'
    $run = ($argsList | Where-Object { $_ -like 'run=*' }) -replace '^run=', ''
    $free = Get-FreeMB
    $waited = 0
    while ($free -lt 1536 -and $waited -lt 180) {
        Write-Line "[$k/$($runs.Count)] $run : free memory $free MB, under 1.5 GB: waiting"
        Start-Sleep -Seconds 10; $waited += 10; $free = Get-FreeMB
    }
    Write-Line "[$k/$($runs.Count)] $run : processor time in 3 s before the run, top 5: $(Get-TopCpu)"
    Write-Line "[$k/$($runs.Count)] $run : start ($line; free memory $free MB)"
    & 'C:\Program Files\nodejs\node.exe' scripts\proto\run-preload-test.js @argsList
    Write-Line "[$k/$($runs.Count)] $run : run ended, exit $LASTEXITCODE"
    $out = & 'C:\Python313\python.exe' scripts\proto\analyze_preload.py --dir $Dir $run 2>&1
    Write-Line "[$k/$($runs.Count)] $run : $(($out | Select-Object -Last 1))"
}
$out = & 'C:\Python313\python.exe' scripts\proto\analyze_preload.py --dir $Dir --list $List 2>&1
Write-Line "medians: $(($out | Select-Object -Last 1))"
Write-Line "list $name finished"
Set-Content -LiteralPath $done -Value "finished $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" -Encoding UTF8
