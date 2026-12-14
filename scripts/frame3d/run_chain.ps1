# r21: judging runs of several frozen methods, one after another (never two heavy jobs at once).
# Log per method: logs\r21-judging-<method>.log ; overall: logs\r21-chain.log
$p = 'E:\hare krishna\stratup\try-ON'
$log = "$p\logs\r21-chain.log"
$plan = @(
  @{ m = 'm2'; s = 'm2_visual_hull.py'; c = @('clean', 'degraded') },
  @{ m = 'm2b'; s = 'm2b_backlit.py'; c = @('backlit', 'backlit_degraded') },
  @{ m = 'm5'; s = 'm5_hull_lenses.py'; c = @('clean', 'degraded') },
  @{ m = 'm4'; s = 'm4_triposr.py'; c = @('clean', 'degraded') }
)
"chain start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log -Append
foreach ($x in $plan) {
  "$(Get-Date -Format 'HH:mm:ss') start $($x.m)" | Tee-Object -FilePath $log -Append
  & "$p\scripts\frame3d\run_judging.ps1" -Method $x.m -Script $x.s -Conditions $x.c
  "$(Get-Date -Format 'HH:mm:ss') end $($x.m)" | Tee-Object -FilePath $log -Append
}
"chain done $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log -Append
