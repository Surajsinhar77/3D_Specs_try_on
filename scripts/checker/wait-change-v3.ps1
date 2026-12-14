# Checker v3 waiter: exits when any watched file has changed since the start and MinMinutes have
# passed, or when MaxMinutes have passed, or when the clock reaches -Until (HH:mm), whichever is
# first. Checks every 15 s. Prints the change times on exit. Writes nothing.
# usage: powershell -NoProfile -File wait-change-v3.ps1 [-MinMinutes 5] [-MaxMinutes 12] [-Until 09:00]
param([double]$MinMinutes = 5, [double]$MaxMinutes = 12, [string]$Until = "")
$files = "E:\hare krishna\stratup\try-ON\docs\07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md", "E:\hare krishna\stratup\try-ON\docs\research\r9-frontier-models-vs-live-tryon.md"
function Get-Times { $h = @{}; foreach ($f in $files) { $h[$f] = (Get-Item $f).LastWriteTime }; $h }
$start = Get-Date
$stop = $null
if ($Until -ne "") { $stop = [datetime]::ParseExact($Until, "HH:mm", $null) }
$base = Get-Times
while ($true) {
    Start-Sleep -Seconds 15
    $now = Get-Times
    $changed = @($files | Where-Object { $now[$_] -ne $base[$_] })
    $mins = ((Get-Date) - $start).TotalMinutes
    if (($changed.Count -gt 0 -and $mins -ge $MinMinutes) -or $mins -ge $MaxMinutes) { break }
    if ($stop -and (Get-Date) -ge $stop) { break }
}
"waited {0:N1} min; ended {1}" -f $mins, (Get-Date -Format "HH:mm:ss")
foreach ($f in $files) { "{0}  {1}  {2}" -f (Split-Path $f -Leaf), $now[$f].ToString("HH:mm:ss"), $(if ($now[$f] -ne $base[$f]) { "CHANGED" } else { "" }) }
