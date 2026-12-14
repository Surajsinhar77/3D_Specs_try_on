# One light run in Lens Studio's Preview: opens the preview video chooser, "Import From
# Files", loads results\rig\videos\NAME\NAME.mp4, waits, takes 24 captures 1.5 s apart into
# results\rig\snap\ls\OUTNAME\, and makes sheet-OUTNAME.png. Click positions were read from
# results\rig\snap\ls\05_main.png and 15_video_popup.png (window at 0,0, 150 % scale).
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File ls-light-run.ps1 head-v1-back back
param([Parameter(Mandatory = $true)][string]$Video, [Parameter(Mandatory = $true)][string]$OutName)
$ErrorActionPreference = 'Stop'
$s = $PSScriptRoot
$file = "E:\hare krishna\stratup\try-ON\results\rig\videos\$Video\$Video.mp4"
& powershell -NoProfile -ExecutionPolicy Bypass -File "$s\post-input.ps1" -Action click -ProcessName "Lens Studio" -WindowName main -X 1280 -Y 137 | Out-Null
Start-Sleep -Seconds 2
& powershell -NoProfile -ExecutionPolicy Bypass -File "$s\post-input.ps1" -Action click -ProcessName "Lens Studio" -WindowName "Lens Studio" -X 1282 -Y 677 | Out-Null
Start-Sleep -Seconds 2
& powershell -NoProfile -ExecutionPolicy Bypass -File "$s\open-dialog-file.ps1" "Lens Studio" $file
Start-Sleep -Seconds 3
& powershell -NoProfile -ExecutionPolicy Bypass -File "$s\capture-series.ps1" "Lens Studio" "snap\ls\$OutName" 24 1500
$dir = "E:\hare krishna\stratup\try-ON\results\rig\snap\ls\$OutName"
& "C:\Users\Lenovo\Documents\windows-retail-app\builds\x64\release\src\ffmpeg.exe" -hide_banner -loglevel error -y -framerate 1 -i "$dir\c%02d.png" -vf "crop=280:200:12:16,tile=6x4" "$dir\sheet-$OutName.png"
Write-Host "sheet: $dir\sheet-$OutName.png"
