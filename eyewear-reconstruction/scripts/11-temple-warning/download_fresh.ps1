# Item 11: download the fresh frames' photos with item 6b's dl_images.py (robots per host, 4 s apart,
# one line per request in try-ON/logs/fetch-log.csv, never retried). Visible window; log grows per photo.
# Usage: powershell -File download_fresh.ps1 JOB.json LOG.log
param([string]$Job, [string]$Log)
$w = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\work\11-tmp"
$env:TEMP = $w; $env:TMP = $w
"START " + (Get-Date -Format "yyyy-MM-dd HH:mm:ss") | Out-File -FilePath $Log -Append -Encoding utf8
& C:\Python313\python.exe -I "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\scripts\06b-shop\dl_images.py" $Job 2>&1 | ForEach-Object { "$_" | Out-File -FilePath $Log -Append -Encoding utf8; "$_" }
"DONE " + (Get-Date -Format "yyyy-MM-dd HH:mm:ss") | Out-File -FilePath $Log -Append -Encoding utf8
