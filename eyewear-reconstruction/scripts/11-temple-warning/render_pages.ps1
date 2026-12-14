# Item 11: render EyeBuyDirect product pages through the project fetcher (robots.txt as item 6b read it,
# headless Chrome, page copy in try-ON/work/pages/, line in try-ON/logs/fetch-log.csv), 4 s between pages.
# Usage (visible window): powershell -NoExit -File render_pages.ps1 LIST.txt LOG.log
# LIST lines: URL NAME
param([string]$List, [string]$Log)
$w = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\work\11-tmp"
$env:TEMP = $w; $env:TMP = $w
"START " + (Get-Date -Format "yyyy-MM-dd HH:mm:ss") | Tee-Object -FilePath $Log -Append
foreach ($line in Get-Content $List) {
    $parts = $line.Trim() -split '\s+'
    if ($parts.Count -lt 2) { continue }
    $out = & C:\Python313\python.exe -I "E:\hare krishna\stratup\try-ON\scripts\fetch_page.py" $parts[0] $parts[1] --render --chars 100
    ($out | Select-Object -First 4) -join " | " | Tee-Object -FilePath $Log -Append
    Start-Sleep -Seconds 4
}
"RENDER DONE " + (Get-Date -Format "yyyy-MM-dd HH:mm:ss") | Tee-Object -FilePath $Log -Append
