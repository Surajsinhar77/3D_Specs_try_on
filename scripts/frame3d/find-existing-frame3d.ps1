# r21 (frame to 3D): rule 23 check before any download or install.
# Searches C:\Users, C:\Program Files, C:\Python313, C:\ProgramData, all of D:\ and E:\ for files or
# folders whose names show TripoSR, its weights, the Python packages it needs, or glTF tools.
# Writes logs\find-frame3d-<time>.txt. Read only: changes nothing anywhere.
$ErrorActionPreference = 'SilentlyContinue'
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$log = "E:\hare krishna\stratup\try-ON\logs\find-frame3d-$stamp.txt"
$names = @('*triposr*', 'tsr', 'model.ckpt', 'omegaconf', 'einops', 'transformers', 'trimesh',
           'open3d', 'pygltflib', 'torchmcubes', 'mcubes', 'PyMCubes', 'rembg', 'pycolmap',
           'colmap*', '*SunglassesKhronos*', 'dino-vitb16*', 'models--stabilityai--TripoSR',
           'models--facebook--dino-vitb16', 'lpips', 'xatlas', 'pymeshlab', 'meshlab*')
$roots = @('C:\Users', 'C:\Program Files', 'C:\Program Files (x86)', 'C:\Python313', 'C:\ProgramData', 'D:\', 'E:\')
"r21 rule-23 search started $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log
"names: $($names -join ', ')" | Tee-Object -FilePath $log -Append
$count = 0
foreach ($root in $roots) {
  "== $root  $(Get-Date -Format 'HH:mm:ss')" | Tee-Object -FilePath $log -Append
  Get-ChildItem -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue | ForEach-Object {
    $count++
    if ($count % 50000 -eq 0) { Write-Host "  ... $count items looked at, now in $($_.DirectoryName)" }
    foreach ($n in $names) {
      if ($_.Name -like $n) {
        $size = if ($_.PSIsContainer) { 'DIR' } else { "$($_.Length) B" }
        "$size  $($_.FullName)" | Tee-Object -FilePath $log -Append
        break
      }
    }
  }
}
"finished $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss'); items looked at: $count" | Tee-Object -FilePath $log -Append
