# r19 (2026-12-11): memory held by one test Chrome: the browser process with the given process id
# and all processes below it (renderer, graphics, helpers). Prints one line of JSON.
# Usage: powershell -NoProfile -File scripts\proto\chrome-mem.ps1 -RootPid <pid>
param([Parameter(Mandatory = $true)][int]$RootPid)
$all = Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" | Select-Object ProcessId, ParentProcessId, WorkingSetSize, PrivatePageCount, CommandLine
$ids = New-Object System.Collections.Generic.HashSet[int]
[void]$ids.Add($RootPid)
$grew = $true
while ($grew) {
    $grew = $false
    foreach ($p in $all) { if ($ids.Contains([int]$p.ParentProcessId) -and -not $ids.Contains([int]$p.ProcessId)) { [void]$ids.Add([int]$p.ProcessId); $grew = $true } }
}
$mine = $all | Where-Object { $ids.Contains([int]$_.ProcessId) }
$rows = $mine | ForEach-Object {
    $type = 'browser'
    if ($_.CommandLine -match '--type=([a-z-]+)') { $type = $Matches[1] }
    if ($_.CommandLine -match '--utility-sub-type=([A-Za-z.]+)') { $type = "${type}:$($Matches[1])" }
    [pscustomobject]@{ pid = [int]$_.ProcessId; type = $type; wsMB = [math]::Round($_.WorkingSetSize / 1MB, 1); privateMB = [math]::Round($_.PrivatePageCount / 1MB, 1) }
}
$out = [pscustomobject]@{
    count = @($rows).Count
    workingSetMB = [math]::Round((($rows | Measure-Object wsMB -Sum).Sum), 1)
    privateMB = [math]::Round((($rows | Measure-Object privateMB -Sum).Sum), 1)
    processes = @($rows)
}
$out | ConvertTo-Json -Compress -Depth 4
