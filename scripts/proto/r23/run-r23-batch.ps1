# r23 (2026-12-13): run a list of r23 shop page runs (run-r23-test.js) one after another, each
# followed by its numbers (analyze_r23.py). A COPY of scripts/proto/run-preload-batch.ps1 (r19, r20)
# with these changes: the r23 runner and analysis; the memory gate of the r23 brief before each run
# (committed memory + 1.2 GB measured cost of one test Chrome + 1 GB margin must stay within the
# commit limit, and C: must have at least 0.5 GB free; else wait up to 10 minutes, then skip the run
# and write it down); the gate's numbers are written into the log before each run.
# Meant for a visible window, started WITHOUT -NoExit (the window closes when the list is done).
#
# Usage (from the project folder; the r23 server must be running):
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\proto\r23\run-r23-batch.ps1 -List scripts\proto\r23\lists\t1-judged.txt
# A list file has one run per line: the arguments of run-r23-test.js; lines starting with # are skipped.
# Log: logs\r23-batch-<list>-<time>.log. When the list is done it writes results\proto\r23\batch-done-<list>.txt
param([Parameter(Mandatory = $true)][string]$List)

$project = Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $PSScriptRoot))
Set-Location $project
$name = [System.IO.Path]::GetFileNameWithoutExtension($List)
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$log = Join-Path $project "logs\r23-batch-$name-$stamp.log"
$done = Join-Path $project "results\proto\r23\batch-done-$name.txt"
New-Item -ItemType Directory -Force -Path (Join-Path $project "results\proto\r23") | Out-Null
if (Test-Path -LiteralPath $done) { Remove-Item -LiteralPath $done }
$host.UI.RawUI.WindowTitle = "r23 batch $name (closes by itself when done)"
function Write-Line([string]$text) {
    $line = "{0} {1}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $text
    Write-Host $line
    Add-Content -LiteralPath $log -Value $line -Encoding UTF8
}
function Get-Gate {
    $pm = Get-CimInstance Win32_PerfFormattedData_PerfOS_Memory
    $os = Get-CimInstance Win32_OperatingSystem
    $c = Get-PSDrive C
    $committed = [math]::Round($pm.CommittedBytes / 1MB); $limit = [math]::Round($pm.CommitLimit / 1MB)
    $cfree = [math]::Round($c.Free / 1MB); $free = [math]::Round($os.FreePhysicalMemory / 1024)
    $ok = (($committed + 1229 + 1024) -le $limit) -and ($cfree -ge 512)
    [pscustomobject]@{ committedMB = $committed; limitMB = $limit; freeRamMB = $free; cFreeMB = $cfree; ok = $ok }
}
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
    $g = Get-Gate
    $waited = 0
    while (-not $g.ok -and $waited -lt 600) {
        Write-Line "[$k/$($runs.Count)] $run : memory gate closed (committed $($g.committedMB) MB + 2253 MB > limit $($g.limitMB) MB, or C: $($g.cFreeMB) MB < 512 MB): waiting"
        Start-Sleep -Seconds 15; $waited += 15; $g = Get-Gate
    }
    if (-not $g.ok) { Write-Line "[$k/$($runs.Count)] $run : SKIPPED, memory gate still closed after 10 minutes"; continue }
    Write-Line "[$k/$($runs.Count)] $run : gate open: committed $($g.committedMB) MB of $($g.limitMB) MB, free RAM $($g.freeRamMB) MB, C: free $($g.cFreeMB) MB"
    Write-Line "[$k/$($runs.Count)] $run : processor time in 3 s before the run, top 5: $(Get-TopCpu)"
    Write-Line "[$k/$($runs.Count)] $run : start ($line)"
    & 'C:\Program Files\nodejs\node.exe' scripts\proto\r23\run-r23-test.js @argsList
    Write-Line "[$k/$($runs.Count)] $run : run ended, exit $LASTEXITCODE"
    $out = & 'C:\Python313\python.exe' scripts\proto\r23\analyze_r23.py $run 2>&1
    Write-Line "[$k/$($runs.Count)] $run : $(($out | Select-Object -Last 1))"
}
Write-Line "list $name finished"
Set-Content -LiteralPath $done -Value "finished $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" -Encoding UTF8
