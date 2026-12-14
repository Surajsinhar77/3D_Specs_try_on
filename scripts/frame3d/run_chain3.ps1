# r21 (21:00): third chain, under the lead's 20:58 memory gate. Chain 2 was stopped during the evaluation of
# M4 J2 degraded (its 3D file and time were already written). Here: evaluate M4 J2 degraded, run M4 J3 and J4
# degraded (new gate inside run_judging.ps1), then the v2 re-measure of everything (remeasure_all.ps1).
$p = 'E:\hare krishna\stratup\try-ON'
$log = "$p\logs\r21-chain3.log"
$env:TEMP = "$p\work\frame3d-tmp"; $env:TMP = $env:TEMP; $env:PYTHONUNBUFFERED = '1'
"chain3 start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -Append -Encoding utf8 $log
for ($w = 0; $w -lt 21; $w++) {
  $o = Get-CimInstance Win32_OperatingSystem
  $com = ($o.TotalVirtualMemorySize - $o.FreeVirtualMemory) / 1MB
  if ($com -le ($o.TotalVirtualMemorySize / 1MB) - 2) { break }
  Start-Sleep -Seconds 30
}
"$(Get-Date -Format 'HH:mm:ss') evaluate m4 J2 degraded (committed $([math]::Round($com,2)) GB)" | Out-File -Append -Encoding utf8 $log
& "$p\scripts\frame3d\evaluate.ps1" -Id J2 -Glb "m4\judging\degraded\J2.glb" -Name "m4/judging_degraded/J2" 2>&1 | Out-File -Append -Encoding utf8 "$p\logs\r21-judging-m4.log"
"$(Get-Date -Format 'HH:mm:ss') start m4 J3, J4 degraded" | Out-File -Append -Encoding utf8 $log
& "$p\scripts\frame3d\run_judging.ps1" -Method m4 -Script m4_triposr.py -Frames @('J3', 'J4') -Conditions @('degraded')
"$(Get-Date -Format 'HH:mm:ss') end m4; start remeasure v2" | Out-File -Append -Encoding utf8 $log
& "$p\scripts\frame3d\remeasure_all.ps1"
"chain3 done $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -Append -Encoding utf8 $log
