# r21: one comparison sheet per judging frame: the true model and every method, held-out view V1 and V2.
# Writes results\frame3d\sheets\final_<ID>.png
$p = 'E:\hare krishna\stratup\try-ON'
$r = "$p\results\frame3d\renders"
foreach ($id in @('J1', 'J2', 'J3', 'J4')) {
  $a = @()
  foreach ($v in @('V1', 'V2')) {
    $a += "LABEL=$id true $v"; $a += "$r\$id\heldout\$($v)_photo.png"
    foreach ($m in @(@('m1', 'judging_clean', 'M1'), @('m2', 'judging_clean', 'M2'), @('m2b', 'judging_backlit', 'M2b'), @('m5', 'judging_clean', 'M5'), @('m4', 'judging_clean', 'M4'))) {
      $f = "$r\$($m[0])\$($m[1])\$id\heldout\$($v)_photo.png"
      if (Test-Path $f) { $a += "LABEL=$($m[2]) $v"; $a += $f }
    }
  }
  & C:\Python313\python.exe "$p\scripts\frame3d\sheet.py" "$p\results\frame3d\sheets\final_$id.png" 6 0.3 @a
}
