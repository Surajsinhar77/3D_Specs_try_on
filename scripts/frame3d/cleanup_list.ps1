# r21 disk clean-up, step 1 of 2: LIST what would be deleted (nothing is deleted here).
# Only r21's own files. Writes logs\r21-cleanup-list.txt with path and size of each item.
$p = 'E:\hare krishna\stratup\try-ON'
$out = "$p\logs\r21-cleanup-list.txt"
$items = @(
  "$p\work\frame3d-tmp",                               # scratch (jobs, params, torch's empty folder)
  "$p\work\chrome-rig\frame3d",                        # headless Chrome profile of the renders
  "$p\results\frame3d\renders_degraded",               # degraded input pictures: degrade.py makes them again (fixed seeds)
  "$p\models\triposr\model.ckpt",                      # 1.68 GB TripoSR weights: re-download from Hugging Face
  "$p\work\downloads\triposr-code",                    # TripoSR code: only needed to run M4 again
  "$p\work\pylib",                                     # omegaconf, einops, antlr4: only for M4
  "$p\work\hf-cache"                                   # DINO config.json: only for M4
)
# true-model ring and backlit-ring input pictures (render.js makes them again); product and held-out
# pictures and every method's held-out renders are kept (the visual measure and sheets use them)
foreach ($id in @('T1', 'T2', 'T3', 'J1', 'J2', 'J3', 'J4')) { $items += "$p\results\frame3d\renders\$id\ring"; $items += "$p\results\frame3d\renders\$id\ring_backlit" }
# tuning 3D files of all methods (after their v2 re-measure; numbers stay in the compare json files)
$items += (Get-ChildItem "$p\results\frame3d" -Recurse -File -Filter 'T?.glb' | Where-Object { $_.FullName -match '\\(tuning|tune)\\' } | ForEach-Object { $_.FullName })
# M5's intermediate copies of the M2 hull (made inside each M5 run; not judged, not cited)
$items += (Get-ChildItem "$p\results\frame3d\m5\judging" -Recurse -Directory -Filter '_hull' -ErrorAction SilentlyContinue | ForEach-Object { $_.FullName })
$total = 0
"r21 clean-up list made $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -Encoding utf8 $out
foreach ($i in $items) {
  if (-not (Test-Path -LiteralPath $i)) { "MISSING $i" | Out-File -Append -Encoding utf8 $out; continue }
  $it = Get-Item -LiteralPath $i
  $b = if ($it.PSIsContainer) { (Get-ChildItem -LiteralPath $i -Recurse -File -Force | Measure-Object Length -Sum).Sum } else { $it.Length }
  $total += $b
  ("{0,14:N0}  {1}" -f $b, $i) | Out-File -Append -Encoding utf8 $out
}
("TOTAL {0:N0} bytes ({1:N1} MB)" -f $total, ($total / 1MB)) | Out-File -Append -Encoding utf8 $out
Get-Content $out
