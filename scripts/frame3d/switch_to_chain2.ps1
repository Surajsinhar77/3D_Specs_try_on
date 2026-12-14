# r21 (20:05): wait until the first chain has finished M2b, stop that chain before it runs M5 on all
# frames, stop any M5 process it may just have started, then start run_chain2.ps1 (no -NoExit).
# Log: logs\r21-switch.log
$p = 'E:\hare krishna\stratup\try-ON'
$log = "$p\logs\r21-switch.log"
"wait start $(Get-Date -Format 'HH:mm:ss')" | Out-File -Append -Encoding utf8 $log
while (-not (Select-String -Path "$p\logs\r21-chain.log" -Pattern 'end m2b' -Quiet)) { Start-Sleep -Seconds 2 }
$chain = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -match 'run_chain\.ps1' }
foreach ($c in $chain) {
  # stop its children first (a just-started m5 run, if any)
  Get-CimInstance Win32_Process -Filter "ParentProcessId=$($c.ProcessId)" | Where-Object { $_.Name -ne 'conhost.exe' } | ForEach-Object {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($_.ProcessId)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
    "stopped child $($_.ProcessId) $($_.Name)" | Out-File -Append -Encoding utf8 $log
    Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue
  }
  Stop-Process -Id $c.ProcessId -Force -ErrorAction SilentlyContinue
  "stopped chain $($c.ProcessId) at $(Get-Date -Format 'HH:mm:ss')" | Out-File -Append -Encoding utf8 $log
}
Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'm5_hull_lenses' } | ForEach-Object {
  Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue; "stopped m5 python $($_.ProcessId)" | Out-File -Append -Encoding utf8 $log }
Start-Process powershell.exe -ArgumentList '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', "`"$p\scripts\frame3d\run_chain2.ps1`"" -WindowStyle Normal
"chain2 started $(Get-Date -Format 'HH:mm:ss')" | Out-File -Append -Encoding utf8 $log
