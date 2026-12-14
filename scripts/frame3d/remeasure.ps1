# r21: measure again (no new render, no new method run) every judging output of one method with the
# current measure.py, then summarize. Used once for M1 after measure.py's far-point search change (18:33).
# Usage: remeasure.ps1 -Method m1 -Conditions clean,degraded
param([string]$Method, [string[]]$Conditions = @('clean', 'degraded'))
$p = 'E:\hare krishna\stratup\try-ON'
$env:TEMP = "$p\work\frame3d-tmp"; $env:TMP = $env:TEMP; $env:PYTHONUNBUFFERED = '1'
$log = "$p\logs\r21-remeasure-$Method.log"
"start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log
foreach ($c in $Conditions) {
  foreach ($id in @('J1', 'J2', 'J3', 'J4')) {
    $glb = "$p\results\frame3d\$Method\judging\$c\$id.glb"
    if (-not (Test-Path $glb)) { "$id $c no GLB (failed run), skipped" | Tee-Object -FilePath $log -Append; continue }
    if ($id -eq 'J4') { $g = "$p\work\downloads\sunglasses-khronos\SunglassesKhronos.glb"; $lab = 'j4' } else { $g = "$p\results\frame3d\gt\$id\$id.glb"; $lab = 'gt' }
    $d = "$p\results\frame3d\eval\$($Method)_judging_$($c)_$id"
    & C:\Python313\python.exe "$p\scripts\frame3d\measure.py" compare $g $lab $glb "$d\geometry_dims_components.json" 2>&1 | Out-Null
    & C:\Python313\python.exe "$p\scripts\frame3d\summarize.py" $d 2>&1 | Select-Object -Last 1 | Tee-Object -FilePath $log -Append
    "$(Get-Date -Format 'HH:mm:ss') $id $c re-measured" | Tee-Object -FilePath $log -Append
  }
}
"done $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log -Append
