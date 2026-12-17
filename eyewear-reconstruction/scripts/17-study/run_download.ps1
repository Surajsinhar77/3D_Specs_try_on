# Study 17: run the EXISTING downloader (scripts/06b-shop/dl_images.py, unchanged) on one merged job,
# output shown in this window and copied to a log for the waiter.
# Usage: powershell -File run_download.ps1 JOB.json LOG.txt
param([string]$Job, [string]$Log)
$env:TEMP = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\work\17-study\tmp"; $env:TMP = $env:TEMP
"START " + (Get-Date -Format "HH:mm:ss") | Tee-Object -FilePath $Log
& C:\Python313\python.exe -I "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\scripts\06b-shop\dl_images.py" $Job | Tee-Object -FilePath $Log -Append
"ALL DONE " + (Get-Date -Format "HH:mm:ss") | Tee-Object -FilePath $Log -Append
