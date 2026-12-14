# Usage: powershell -NoProfile -File start-server.ps1
# Starts scripts\rig\server.js in its own visible window (title "try-ON rig server"), with
# TEMP inside work\chrome-rig\server-tmp. First stops an earlier rig server window started
# by this script (found by its window title), and only that. Prints the new process ids.
$project = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$tmp = Join-Path $project 'work\chrome-rig\server-tmp'
New-Item -ItemType Directory -Force -Path $tmp | Out-Null

$old = Get-CimInstance Win32_Process -Filter "Name='node.exe'" | Where-Object { $_.CommandLine -like '*scripts\rig\server.js*' }
foreach ($proc in $old) {
    $parent = Get-CimInstance Win32_Process -Filter "ProcessId=$($proc.ParentProcessId)"
    Stop-Process -Id $proc.ProcessId -Force
    if ($parent -and $parent.Name -eq 'powershell.exe' -and $parent.CommandLine -like '*try-ON rig server*') {
        Stop-Process -Id $parent.ProcessId -Force
    }
    "stopped earlier rig server, node pid $($proc.ProcessId)"
}

$env:TEMP = $tmp
$env:TMP = $tmp
$server = Join-Path $PSScriptRoot 'server.js'
$cmdline = "`$host.UI.RawUI.WindowTitle = 'try-ON rig server (port 8791)'; & 'C:\Program Files\nodejs\node.exe' '$server'"
$window = Start-Process -FilePath 'powershell.exe' -ArgumentList '-NoExit', '-NoProfile', '-Command', $cmdline -WorkingDirectory $project -PassThru
Start-Sleep -Seconds 3
$node = Get-CimInstance Win32_Process -Filter "Name='node.exe'" | Where-Object { $_.CommandLine -like '*scripts\rig\server.js*' }
"window pid $($window.Id); node pid $($node.ProcessId)"
Get-Content (Join-Path $project 'logs\rig-server.log') -Tail 1
