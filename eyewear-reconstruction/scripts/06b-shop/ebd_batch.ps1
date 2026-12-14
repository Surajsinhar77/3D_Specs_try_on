# For each "PAGE_NAME PRODUCT_ID FRAME_ID" line: make the draft record and job (ebd_collect.py),
# then merge all jobs into one file for dl_images.py.
# Usage: powershell -File ebd_batch.ps1 LIST.txt MERGED_JOB.json
param([string]$List, [string]$Merged)
$w = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\work\06b-tmp"
$env:TEMP = $w; $env:TMP = $w
$pages = "E:\hare krishna\stratup\try-ON\work\pages\www.eyebuydirect.com"
$data = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\data\shop-frames\eyebuydirect"
$s = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\scripts\06b-shop"
New-Item -ItemType Directory -Force "$w\meta" | Out-Null
$all = @()
foreach ($line in Get-Content $List) {
    $p = $line.Trim() -split '\s+'
    if ($p.Count -lt 3) { continue }
    $dir = Join-Path $data $p[2]
    & C:\Python313\python.exe -I "$s\ebd_collect.py" "$pages\$($p[0]).html" $p[1] $dir "$w\meta\$($p[2]).json" "$w\meta\$($p[2])-job.json"
    if (Test-Path "$w\meta\$($p[2])-job.json") { $all += (Get-Content "$w\meta\$($p[2])-job.json" -Raw | ConvertFrom-Json) }
}
$all | ConvertTo-Json -Depth 3 | Set-Content -Path $Merged -Encoding utf8
"jobs: " + $all.Count
