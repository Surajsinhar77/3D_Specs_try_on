# r18: the machine's state at one moment, read only: processor clock against its maximum,
# power (battery or mains), processor load, the graphics chip's busiest users (Windows' GPU
# Engine counters, 3D engine), and the 5 programs that used the most processor time in 3 s.
# Usage: powershell -NoProfile -File scripts\proto\machine-state.ps1
$p = Get-CimInstance Win32_Processor
"time $(Get-Date -Format 'HH:mm:ss')"
"processor: $($p.Name); clock now $($p.CurrentClockSpeed) MHz, max $($p.MaxClockSpeed) MHz; load $($p.LoadPercentage)%"
try {
    $perf = (Get-Counter '\Processor Information(_Total)\% Processor Performance' -ErrorAction Stop).CounterSamples[0].CookedValue
    "processor performance (share of base clock): $([math]::Round($perf, 1))%"
} catch { "processor performance counter: not read ($($_.Exception.Message))" }
$b = Get-CimInstance Win32_Battery -ErrorAction SilentlyContinue
if ($b) { "battery: status $($b.BatteryStatus) (2 = on mains), charge $($b.EstimatedChargeRemaining)%" } else { "battery: none found" }
try {
    $s = (Get-Counter '\GPU Engine(*engtype_3D)\Utilization Percentage' -ErrorAction Stop).CounterSamples | Where-Object { $_.CookedValue -gt 0.5 }
    $byPid = $s | ForEach-Object { if ($_.InstanceName -match 'pid_(\d+)_') { [pscustomobject]@{ Pid = [int]$Matches[1]; Pct = $_.CookedValue } } } |
        Group-Object Pid | ForEach-Object { [pscustomobject]@{ Pid = [int]$_.Name; Pct = [math]::Round(($_.Group | Measure-Object Pct -Sum).Sum, 1) } } |
        Sort-Object Pct -Descending | Select-Object -First 6
    $gpu = $byPid | ForEach-Object { $n = (Get-Process -Id $_.Pid -ErrorAction SilentlyContinue).Name; "$n ($($_.Pid)) $($_.Pct)%" }
    "graphics chip 3D use by program: $($gpu -join ', ')"
} catch { "GPU counters: not read ($($_.Exception.Message))" }
$a = @{}; Get-Process | ForEach-Object { $a[$_.Id] = $_.CPU }
Start-Sleep -Seconds 3
$rows = Get-Process | ForEach-Object { $before = $a[$_.Id]; if ($null -ne $before -and $null -ne $_.CPU) { [pscustomobject]@{ Name = $_.Name; S = [math]::Round($_.CPU - $before, 2) } } }
"processor time in 3 s, top 5: " + (($rows | Sort-Object S -Descending | Select-Object -First 5 | ForEach-Object { "$($_.Name) $($_.S) s" }) -join ', ')
$os = Get-CimInstance Win32_OperatingSystem
"free memory: $([math]::Round($os.FreePhysicalMemory / 1024)) MB"
