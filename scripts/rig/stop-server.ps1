# Usage: powershell -NoProfile -File stop-server.ps1
# Stops the rig server started by start-server.ps1 (node running scripts\rig\server.js) and
# its window (title "try-ON rig server"), and nothing else.
$found = Get-CimInstance Win32_Process -Filter "Name='node.exe'" | Where-Object { $_.CommandLine -like '*scripts\rig\server.js*' }
if (-not $found) { 'no rig server running' }
foreach ($proc in $found) {
    $parent = Get-CimInstance Win32_Process -Filter "ProcessId=$($proc.ParentProcessId)"
    Stop-Process -Id $proc.ProcessId -Force
    "stopped rig server, node pid $($proc.ProcessId)"
    if ($parent -and $parent.Name -eq 'powershell.exe' -and $parent.CommandLine -like '*try-ON rig server*') {
        Stop-Process -Id $parent.ProcessId -Force
        "closed its window, pid $($parent.ProcessId)"
    }
}
