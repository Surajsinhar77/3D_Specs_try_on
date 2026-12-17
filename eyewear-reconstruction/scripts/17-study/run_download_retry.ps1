# Study 17: rerun the EXISTING downloader (dl_images.py, unchanged) on one job up to MaxRuns times, GapSec apart.
# Why: static.zennioptical.com name lookups fail on and off from this PC (06b K10, K11; again 2026-12-16 12:05);
# dl_images.py stops a host at its first failure and skips files already on disk, so a rerun continues.
# Bounded (rule 25): what is still missing after MaxRuns is recorded and skipped, never retried forever.
# Usage: powershell -File run_download_retry.ps1 JOB.json LOG.txt [MaxRuns] [GapSec]
param([string]$Job, [string]$Log, [int]$MaxRuns = 6, [int]$GapSec = 180)
$env:TEMP = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\work\17-study\tmp"; $env:TMP = $env:TEMP
$items = Get-Content $Job -Raw | ConvertFrom-Json
"START " + (Get-Date -Format "HH:mm:ss") + " files in job: " + $items.Count | Tee-Object -FilePath $Log
for ($i = 1; $i -le $MaxRuns; $i++) {
    "RUN $i at " + (Get-Date -Format "HH:mm:ss") | Tee-Object -FilePath $Log -Append
    & C:\Python313\python.exe -I "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\scripts\06b-shop\dl_images.py" $Job | Select-String -NotMatch '^EXISTS' | Tee-Object -FilePath $Log -Append | Select-Object -Last 3
    $have = @($items | Where-Object { Test-Path $_.dest }).Count
    "after run ${i}: $have of " + $items.Count + " files on disk" | Tee-Object -FilePath $Log -Append
    if ($have -ge $items.Count) { break }
    if ($i -lt $MaxRuns) { Start-Sleep -Seconds $GapSec }
}
"ALL DONE " + (Get-Date -Format "HH:mm:ss") | Tee-Object -FilePath $Log -Append
