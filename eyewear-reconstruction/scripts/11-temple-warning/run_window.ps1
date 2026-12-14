# Item 11: run one set (fresh or dev) in a visible window; the log grows one line per frame and variant.
# Usage: powershell -NoExit -File run_window.ps1 fresh|dev OUT_DIR LOG
param([string]$Set, [string]$Out, [string]$Log)
$w = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\work\11-tmp"
$env:TEMP = $w; $env:TMP = $w
& C:\Python313\python.exe "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\scripts\11-temple-warning\run11.py" $Set $Out $Log
"WINDOW DONE " + (Get-Date -Format "yyyy-MM-dd HH:mm:ss") | Out-File -FilePath $Log -Append -Encoding utf8
