# r23 (2026-12-13): the machine line before a judged batch: committed memory, commit limit, free
# memory, C: and E: free, the memory gate of the brief (committed + 1.2 GB measured cost of one test
# Chrome + 1 GB margin <= commit limit, and C: >= 0.5 GB free), the owner's own Chrome (browser
# process 34632, left open on purpose; lead 02:09) with its processor time over 3 s, and every
# process whose command line holds "try-ON". Writes results\proto\r23\gate-<Label>.json and prints it.
# Usage: powershell -NoProfile -File scripts\proto\r23\gate.ps1 -Label t1-judged
param([Parameter(Mandatory = $true)][string]$Label, [int]$OwnerChromePid = 34632)
$project = Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $PSScriptRoot))
$pm = Get-CimInstance Win32_PerfFormattedData_PerfOS_Memory
$os = Get-CimInstance Win32_OperatingSystem
$committed = [math]::Round($pm.CommittedBytes / 1MB); $limit = [math]::Round($pm.CommitLimit / 1MB)
$cfree = [math]::Round((Get-PSDrive C).Free / 1MB); $efree = [math]::Round((Get-PSDrive E).Free / 1MB)
$owner = Get-Process -Id $OwnerChromePid -ErrorAction SilentlyContinue
$ownerCpu = $null
if ($owner) {
    $ids = @($OwnerChromePid) + @(Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" | Where-Object { $_.ParentProcessId -eq $OwnerChromePid } | ForEach-Object { [int]$_.ProcessId })
    $a = @{}; foreach ($i in $ids) { $p = Get-Process -Id $i -ErrorAction SilentlyContinue; if ($p) { $a[$i] = $p.CPU } }
    Start-Sleep -Seconds 3
    $s = 0.0; foreach ($i in $ids) { $p = Get-Process -Id $i -ErrorAction SilentlyContinue; if ($p -and $null -ne $a[$i]) { $s += ($p.CPU - $a[$i]) } }
    $ownerCpu = [math]::Round($s, 2)
}
$proj = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'try-ON' } | ForEach-Object { "$($_.ProcessId) $($_.Name) $($_.CommandLine.Substring(0, [Math]::Min(110, $_.CommandLine.Length)))" }
$out = [pscustomobject]@{
    label = $Label; time = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'); committedMB = $committed; commitLimitMB = $limit
    freeRamMB = [math]::Round($os.FreePhysicalMemory / 1024); cFreeMB = $cfree; eFreeMB = $efree
    gateOpen = ((($committed + 1229 + 1024) -le $limit) -and ($cfree -ge 512))
    ownerChrome = [pscustomobject]@{ pid = $OwnerChromePid; running = [bool]$owner; processes = if ($owner) { $ids.Count } else { 0 }; cpuSecondsIn3s = $ownerCpu }
    projectProcesses = @($proj)
}
$json = $out | ConvertTo-Json -Depth 4
Set-Content -LiteralPath (Join-Path $project "results\proto\r23\gate-$Label.json") -Value $json -Encoding UTF8
$json
