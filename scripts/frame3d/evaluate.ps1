# r21: evaluate one reconstruction against its true model (all five measures except time, which
# the method run records). Needs server.js running on 8793.
# Usage: evaluate.ps1 -Id J1 -Glb <path under results\frame3d> -Name <render name, e.g. m1/clean/J1>
param([string]$Id, [string]$Glb, [string]$Name)
$p = 'E:\hare krishna\stratup\try-ON'
$env:TEMP = "$p\work\frame3d-tmp"; $env:TMP = $env:TEMP
$py = 'C:\Python313\python.exe'
$s = "$p\scripts\frame3d"
if ($Id -eq 'J4') { $true_glb = "$p\work\downloads\sunglasses-khronos\SunglassesKhronos.glb"; $lab = 'j4' } else { $true_glb = "$p\results\frame3d\gt\$Id\$Id.glb"; $lab = 'gt' }
$rel = $Glb.Replace('\', '/')
$outdir = "$p\results\frame3d\eval\$($Name.Replace('/', '_'))"
New-Item -ItemType Directory -Force $outdir | Out-Null
& $py "$s\measure.py" compare $true_glb $lab "$p\results\frame3d\$Glb" "$outdir\geometry_dims_components_v2.json" | Out-Null
if ($LASTEXITCODE -ne 0) { "measure FAILED for $Name" }
& $py "$s\make_jobs.py" eval $Name "/res/$rel" | Out-Null
$job = "$p\work\frame3d-tmp\jobs\eval_$($Name.Replace('/', '_')).json"
& node "$s\render.js" $job 2>&1 | Out-File -Encoding utf8 "$outdir\render.log"
& $py "$s\eval_visual.py" $Id $Name "$outdir\visual.json"
& $py "$s\summarize.py" $outdir _v2
