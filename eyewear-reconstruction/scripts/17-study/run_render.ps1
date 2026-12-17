# Study 17: render a list of pages with the EXISTING renderer (scripts/06b-shop/render_pages.ps1,
# unchanged), output shown in this window and copied to a log for the waiter.
# Usage: powershell -File run_render.ps1 LIST.txt LOG.txt
param([string]$List, [string]$Log)
"START " + (Get-Date -Format "HH:mm:ss") + "  pages: " + (Get-Content $List).Count | Tee-Object -FilePath $Log
& powershell -File "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\scripts\06b-shop\render_pages.ps1" $List | Tee-Object -FilePath $Log -Append
"ALL DONE " + (Get-Date -Format "HH:mm:ss") | Tee-Object -FilePath $Log -Append
