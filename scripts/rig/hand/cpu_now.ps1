# r15: which processes use the CPU right now (CPU seconds used over a 3-s window, top 10).
# Reads only. Usage: powershell -NoProfile -File cpu_now.ps1
$a = @{}; Get-Process | ForEach-Object { $a[$_.Id] = $_.CPU }
Start-Sleep -Seconds 3
$rows = Get-Process | ForEach-Object {
    $before = $a[$_.Id]
    if ($null -ne $before -and $null -ne $_.CPU) { [pscustomobject]@{ Name = $_.Name; Id = $_.Id; CpuSecondsIn3s = [math]::Round($_.CPU - $before, 2) } }
}
$rows | Sort-Object CpuSecondsIn3s -Descending | Select-Object -First 10 | Format-Table -AutoSize
