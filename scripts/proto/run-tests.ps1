# Run a list of rig runs of the gesture prototype one after another, each followed by its
# analysis (r17, 2026-12-11). Meant for a visible window.
#
# Usage (from the project folder; the prototype server must be running):
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\proto\run-tests.ps1 -List scripts\proto\lists\judged.txt
# A list file has one run per line: the arguments of run-rig-test.js (run=NAME video=VIDEO ...);
# lines starting with # are skipped. Before each run the free memory is read; under 1.5 GB it
# waits (up to 3 minutes), as the project's rules ask. Log: logs\proto-tests-<list>-<time>.log
param([Parameter(Mandatory = $true)][string]$List)

$project = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
Set-Location $project
$name = [System.IO.Path]::GetFileNameWithoutExtension($List)
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$log = Join-Path $project "logs\proto-tests-$name-$stamp.log"
function Write-Line([string]$text) {
    $line = "{0} {1}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $text
    Write-Host $line
    Add-Content -LiteralPath $log -Value $line -Encoding UTF8
}
function Get-FreeMB { [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024) }
# r18: the 5 programs that used the most processor time in 3 s (the owner's own programs may run)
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
    Write-Line "[$k/$($runs.Count)] $run : recording ($line; free memory $free MB)"
    & 'C:\Program Files\nodejs\node.exe' scripts\proto\run-rig-test.js @argsList
    Write-Line "[$k/$($runs.Count)] $run : recording ended, exit $LASTEXITCODE"
    $out = & 'C:\Python313\python.exe' scripts\proto\analyze_gesture_run.py $run 2>&1
    $code = $LASTEXITCODE
    $verdicts = ($out | Select-String -Pattern '"L[0-9]' | ForEach-Object { $_.Line.Trim() }) -join ' '
    Write-Line "[$k/$($runs.Count)] $run : analysis exit $code; $verdicts"
    if ($code -ne 0) { $out | Select-Object -Last 5 | ForEach-Object { Write-Line "    $_" } }
}
Write-Line "list $name finished"
