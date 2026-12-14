# r21: second judging chain (20:03 decision, time; degraded added 20:06 at the lead's word): M5 only on the clear-lens frames J1 and J2, clean and degraded
# (for tinted lenses M5 adds nothing to M2 by its design), then M4 (TripoSR) on all frames and conditions.
$p = 'E:\hare krishna\stratup\try-ON'
$log = "$p\logs\r21-chain2.log"
"chain2 start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -Append -Encoding utf8 $log
"$(Get-Date -Format 'HH:mm:ss') start m5 (J1, J2 clean and degraded)" | Out-File -Append -Encoding utf8 $log
& "$p\scripts\frame3d\run_judging.ps1" -Method m5 -Script m5_hull_lenses.py -Frames @('J1', 'J2') -Conditions @('clean', 'degraded')
"$(Get-Date -Format 'HH:mm:ss') end m5" | Out-File -Append -Encoding utf8 $log
"$(Get-Date -Format 'HH:mm:ss') start m4" | Out-File -Append -Encoding utf8 $log
& "$p\scripts\frame3d\run_judging.ps1" -Method m4 -Script m4_triposr.py -Conditions @('clean', 'degraded')
"$(Get-Date -Format 'HH:mm:ss') end m4" | Out-File -Append -Encoding utf8 $log
"$(Get-Date -Format 'HH:mm:ss') start remeasure v2" | Out-File -Append -Encoding utf8 $log
& "$p\scripts\frame3d\remeasure_all.ps1"
"chain2 done $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -Append -Encoding utf8 $log
