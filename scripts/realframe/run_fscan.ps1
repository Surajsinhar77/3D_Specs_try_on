# r22: choose the focal length on BUILD photo #2 only (plan A.3 fallback): pose fit v2 at several f.
$r = "E:\hare krishna\stratup\try-ON\results\realframe"
$sc = "E:\hare krishna\stratup\try-ON\scripts\realframe"
foreach ($f in 600, 750, 900, 1100, 1400) {
  & "$sc\run_logged.ps1" -Name "fscan-f$f" -Script "$sc\pose_fit2.py" "$r\build_v8\frame.glb" "$r\build_v8\front_template.json" "$r\masks" "E:\hare krishna\stratup\try-ON\results\frame-capture\20261213-001931" "$r\fscan_v1\f$f" $f 002
}
