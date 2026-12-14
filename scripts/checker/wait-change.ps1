# Checker v2 waiter: exits when any of the three write-ups (r5, r6, r7) has changed since the
# start, but not before MinMinutes, or when MaxMinutes have passed. Checks every 15 s.
# Prints the change times on exit. Writes nothing.
# usage: powershell -NoProfile -File wait-change.ps1 [-MinMinutes 3] [-MaxMinutes 10]
param([double]$MinMinutes = 3, [double]$MaxMinutes = 10)
$dir = "E:\hare krishna\stratup\try-ON\docs\research"
$names = "r5-hands-on-every-product.md", "r6-measurements.md", "r7-snapchat-and-big-platforms.md"
function Get-Times { $h = @{}; foreach ($n in $names) { $h[$n] = (Get-Item (Join-Path $dir $n)).LastWriteTime }; $h }
$start = Get-Date
$base = Get-Times
while ($true) {
    Start-Sleep -Seconds 15
    $now = Get-Times
    $changed = @($names | Where-Object { $now[$_] -ne $base[$_] })
    $mins = ((Get-Date) - $start).TotalMinutes
    if (($changed.Count -gt 0 -and $mins -ge $MinMinutes) -or $mins -ge $MaxMinutes) { break }
}
"waited {0:N1} min; ended {1}" -f $mins, (Get-Date -Format "HH:mm:ss")
foreach ($n in $names) { "{0}  {1}  {2}" -f $n, $now[$n].ToString("HH:mm:ss"), $(if ($now[$n] -ne $base[$n]) { "CHANGED" } else { "" }) }
