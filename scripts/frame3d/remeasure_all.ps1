# r21: measure again, with measure.py v2 (fix of 19:17), every 3D file that was measured with v1.
# No method is run again. Nothing is overwritten: new files get the suffix _v2.
#   floors:  results\frame3d\floor\<ID>_vs_itself_v2.json   (true labels on both sides)
#   judging: results\frame3d\eval\<method>_judging_<cond>_<ID>\geometry_dims_components_v2.json + summary_v2.json
#            (skipped where a _v2 file already exists, i.e. evaluated after the fix)
#   tuning:  <tuning folder>\<ID>_compare_v2.json for every tuning GLB still on disk
# One job at a time, behind the memory gate. Log: logs\r21-remeasure-all-v2.log (appended).
$p = 'E:\hare krishna\stratup\try-ON'
$env:TEMP = "$p\work\frame3d-tmp"; $env:TMP = $env:TEMP; $env:PYTHONUNBUFFERED = '1'
$log = "$p\logs\r21-remeasure-all-v2.log"
$py = 'C:\Python313\python.exe'
$ms = "$p\scripts\frame3d\measure.py"
function Wait-Gate {
  for ($w = 0; $w -lt 21; $w++) {   # up to 10 minutes (lead's rule of 20:58)
    $o = Get-CimInstance Win32_OperatingSystem
    $com = ($o.TotalVirtualMemorySize - $o.FreeVirtualMemory) / 1MB
    $cfree = (Get-PSDrive C).Free / 1GB
    if ($com -le ($o.TotalVirtualMemorySize / 1MB) - 2 -and $cfree -ge 1.2) { return $true }
    "$(Get-Date -Format 'HH:mm:ss') gate closed: committed $([math]::Round($com,2)) GB, C free $([math]::Round($cfree,2)) GB" | Out-File -Append -Encoding utf8 $log
    Start-Sleep -Seconds 30
  }
  return $false
}
function TrueOf($id) { if ($id -eq 'J4') { return @("$p\work\downloads\sunglasses-khronos\SunglassesKhronos.glb", 'j4') } else { return @("$p\results\frame3d\gt\$id\$id.glb", 'gt') } }
"start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -Append -Encoding utf8 $log
foreach ($id in @('J1', 'J2', 'J3', 'J4', 'T1', 'T2', 'T3')) {
  if (-not (Wait-Gate)) { "floor $id NOT RUN (gate)" | Out-File -Append -Encoding utf8 $log; continue }
  $g, $lab = TrueOf $id
  & $py $ms compare $g $lab $g "$p\results\frame3d\floor\$($id)_vs_itself_v2.json" $lab 2>&1 | Select-Object -Last 1 | Out-File -Append -Encoding utf8 $log
  "$(Get-Date -Format 'HH:mm:ss') floor $id v2 done" | Out-File -Append -Encoding utf8 $log
}
foreach ($d in Get-ChildItem "$p\results\frame3d\eval" -Directory) {
  if ($d.Name -notmatch '^(m\w+)_judging_(\w+)_(J\d)$') { continue }
  $m, $c, $id = $Matches[1], $Matches[2], $Matches[3]
  if (Test-Path "$($d.FullName)\geometry_dims_components_v2.json") { "$($d.Name) already v2" | Out-File -Append -Encoding utf8 $log; continue }
  $glb = "$p\results\frame3d\$m\judging\$c\$id.glb"
  if (-not (Test-Path $glb)) { continue }
  if (-not (Wait-Gate)) { "$($d.Name) NOT RUN (gate)" | Out-File -Append -Encoding utf8 $log; continue }
  $g, $lab = TrueOf $id
  & $py $ms compare $g $lab $glb "$($d.FullName)\geometry_dims_components_v2.json" 2>&1 | Out-Null
  & $py "$p\scripts\frame3d\summarize.py" $d.FullName _v2 2>&1 | Select-Object -Last 1 | Out-File -Append -Encoding utf8 $log
  "$(Get-Date -Format 'HH:mm:ss') $($d.Name) v2 done" | Out-File -Append -Encoding utf8 $log
}
foreach ($glb in Get-ChildItem "$p\results\frame3d" -Recurse -File -Filter 'T?.glb' | Where-Object { $_.FullName -match '\\(tuning|tune)\\' }) {
  $id = $glb.BaseName
  if (-not (Wait-Gate)) { "$($glb.FullName) NOT RUN (gate)" | Out-File -Append -Encoding utf8 $log; continue }
  $g, $lab = TrueOf $id
  & $py $ms compare $g $lab $glb.FullName "$($glb.DirectoryName)\$($id)_compare_v2.json" 2>&1 | Out-Null
  "$(Get-Date -Format 'HH:mm:ss') tuning $($glb.FullName.Replace($p,'')) v2 done" | Out-File -Append -Encoding utf8 $log
}
"done $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -Append -Encoding utf8 $log
