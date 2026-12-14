# Render product pages with the project fetcher (robots.txt obeyed, 4 s pacing, copy kept, logged).
# Usage: powershell -File render_pages.ps1 LIST.txt
# LIST.txt: one line per page: URL NAME
param([string]$List)
$w = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\work\06b-tmp"
$env:TEMP = $w; $env:TMP = $w
foreach ($line in Get-Content $List) {
    $parts = $line.Trim() -split '\s+'
    if ($parts.Count -lt 2) { continue }
    & C:\Python313\python.exe -I "E:\hare krishna\stratup\try-ON\scripts\fetch_page.py" $parts[0] $parts[1] --render --chars 100 | Select-Object -First 4
}
"RENDER DONE " + (Get-Date -Format "HH:mm:ss")
