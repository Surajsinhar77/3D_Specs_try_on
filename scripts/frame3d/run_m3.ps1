# r21: M3 (feature points with known cameras) once on every judging frame and condition. Log: logs\r21-judging-m3.log
$p = 'E:\hare krishna\stratup\try-ON'
$env:TEMP = "$p\work\frame3d-tmp"; $env:TMP = $env:TEMP; $env:PYTHONUNBUFFERED = '1'
$log = "$p\logs\r21-judging-m3.log"
"start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log
foreach ($c in @('clean', 'degraded')) {
  foreach ($id in @('J1', 'J2', 'J3', 'J4')) {
    $o = "$p\results\frame3d\m3\judging\$c"
    $t0 = Get-Date
    & C:\Python313\python.exe "$p\scripts\frame3d\m3_features.py" $id $c $o 2>&1 | Tee-Object -FilePath $log -Append
    "$(Get-Date -Format 'HH:mm:ss') m3 $id $c wall_seconds $([math]::Round(((Get-Date)-$t0).TotalSeconds,1))" | Tee-Object -FilePath $log -Append
    & C:\Python313\python.exe "$p\scripts\frame3d\m3_eval.py" $id "$o\$($id)_m3_points.npy" "$o\$($id)_m3_eval.json" 2>&1 | Tee-Object -FilePath $log -Append
  }
}
"done $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log -Append
