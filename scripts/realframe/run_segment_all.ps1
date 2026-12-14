# r22: segment every paper-session photo with the glasses (#2 to #32) and make overlay sheets to look at.
$env:TEMP = "E:\hare krishna\stratup\try-ON\work\realframe-tmp"; $env:TMP = $env:TEMP
$s = "E:\hare krishna\stratup\try-ON\results\frame-capture\20261213-001931"
$out = "E:\hare krishna\stratup\try-ON\results\realframe\masks"
$py = "C:\Python313\python.exe"
$sc = "E:\hare krishna\stratup\try-ON\scripts\realframe"
$files = Get-ChildItem "$s\0*.jpg" | Where-Object { $n = [int]$_.Name.Substring(0, 3); $n -ge 2 -and $n -le 32 } | ForEach-Object { $_.FullName }
& $py "$sc\segment.py" $out @files
$ov = Get-ChildItem "$out\*_overlay.jpg" | Sort-Object Name | ForEach-Object { $_.FullName }
& $py "$sc\view.py" grid "E:\hare krishna\stratup\try-ON\work\realframe-tmp\masks_sheet1.jpg" 4 400 @($ov[0..11])
& $py "$sc\view.py" grid "E:\hare krishna\stratup\try-ON\work\realframe-tmp\masks_sheet2.jpg" 4 400 @($ov[12..23])
& $py "$sc\view.py" grid "E:\hare krishna\stratup\try-ON\work\realframe-tmp\masks_sheet3.jpg" 4 400 @($ov[24..($ov.Count - 1)])
