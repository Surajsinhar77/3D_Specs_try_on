# Rule 23 check before any segmentation-model download: look for SAM-family / rembg model files
# on E:, D: and the user/program folders of C:. Read-only. Writes one log in eyewear-reconstruction\logs.
$root = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction"
$log = Join-Path $root ("logs\05-find-seg-" + (Get-Date -Format "yyyyMMdd-HHmmss") + ".txt")
"start $(Get-Date -Format 'HH:mm:ss')" | Out-File $log -Encoding utf8
$pat = '(?i)(efficient_?sam|mobile_?sam|sam2|sam_vit|sam-vit|u2net|isnet|birefnet|silueta)'
$places = @("E:\", "D:\", "C:\Users", "C:\Program Files", "C:\Program Files (x86)", "C:\Python313", "C:\ProgramData")
foreach ($p in $places) {
  Get-ChildItem -LiteralPath $p -Recurse -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Name -match $pat -and $_.Length -gt 1MB } |
    ForEach-Object { "$($_.FullName)`t$($_.Length)" | Out-File $log -Append -Encoding utf8 }
}
"end $(Get-Date -Format 'HH:mm:ss')" | Out-File $log -Append -Encoding utf8
