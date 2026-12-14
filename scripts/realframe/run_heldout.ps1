# r22: pose fit v2 + silhouette measures on all 28 held-out paper photos (research file A.2), f = 600 px
# (chosen on build photo #2 only, research file D.1). Runs in its own visible window; log in logs\.
param([string]$F = "600", [string]$Tag = "heldout_v1_f600")
$r = "E:\hare krishna\stratup\try-ON\results\realframe"
$sc = "E:\hare krishna\stratup\try-ON\scripts\realframe"
$held = "003 004 005 006 007 008 010 011 012 013 014 015 016 017 018 019 020 021 022 024 025 026 027 028 029 030 031 032".Split(" ")
Write-Host "r22 held-out pose fits ($Tag): 28 photos, about 17 s each; log logs\realframe-$Tag.log"
& "$sc\run_logged.ps1" -Name $Tag -Script "$sc\pose_fit2.py" "$r\build_v8\frame.glb" "$r\build_v8\front_template.json" "$r\masks" "E:\hare krishna\stratup\try-ON\results\frame-capture\20261213-001931" "$r\$Tag" $F @held
Write-Host "done"
