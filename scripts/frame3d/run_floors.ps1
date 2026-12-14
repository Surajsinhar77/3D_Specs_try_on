# r21: measure every true model against itself (the measuring floor) and, on the way, fill the cache
# of hidden true-surface points (measure.py). Log: logs\r21-floors.log
$p = 'E:\hare krishna\stratup\try-ON'
$env:TEMP = "$p\work\frame3d-tmp"; $env:TMP = $env:TEMP; $env:PYTHONUNBUFFERED = '1'
$log = "$p\logs\r21-floors.log"
New-Item -ItemType Directory -Force "$p\results\frame3d\floor" | Out-Null
"start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log
foreach ($id in @('J1', 'J2', 'J3', 'J4', 'T1', 'T2', 'T3')) {
  if ($id -eq 'J4') { $g = "$p\work\downloads\sunglasses-khronos\SunglassesKhronos.glb"; $lab = 'j4' } else { $g = "$p\results\frame3d\gt\$id\$id.glb"; $lab = 'gt' }
  $t0 = Get-Date
  & C:\Python313\python.exe "$p\scripts\frame3d\measure.py" compare $g $lab $g "$p\results\frame3d\floor\$($id)_vs_itself.json" 2>&1 | Select-Object -Last 1 | Tee-Object -FilePath $log -Append
  "$(Get-Date -Format 'HH:mm:ss') $id floor done in $([math]::Round(((Get-Date)-$t0).TotalSeconds,1)) s" | Tee-Object -FilePath $log -Append
}
"done $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log -Append
