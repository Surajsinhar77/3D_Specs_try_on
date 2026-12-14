# For each "SKU" line: make the Zenni draft record and job (zenni_collect.py) from the saved page
# i6b-zenni-p-<SKU>.html, then merge all jobs into one file for dl_images.py.
# Usage: powershell -File zenni_batch.ps1 LIST.txt MERGED_JOB.json
param([string]$List, [string]$Merged)
$w = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\work\06b-tmp"
$env:TEMP = $w; $env:TMP = $w
$pages = "E:\hare krishna\stratup\try-ON\work\pages\www.zennioptical.com"
$data = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\data\shop-frames\zenni"
$s = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\scripts\06b-shop"
New-Item -ItemType Directory -Force "$w\meta" | Out-Null
$all = @()
foreach ($line in Get-Content $List) {
    $sku = $line.Trim()
    if (-not $sku) { continue }
    $id = "zenni-$sku"
    & C:\Python313\python.exe -I "$s\zenni_collect.py" "$pages\i6b-zenni-p-$sku.html" $sku (Join-Path $data $id) "$w\meta\$id.json" "$w\meta\$id-job.json"
    if (Test-Path "$w\meta\$id-job.json") { $all += (Get-Content "$w\meta\$id-job.json" -Raw | ConvertFrom-Json) }
}
$all | ConvertTo-Json -Depth 3 | Set-Content -Path $Merged -Encoding utf8
"jobs: " + $all.Count
