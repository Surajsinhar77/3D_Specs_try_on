# Item 5: run route B in a visible window (it can take several minutes), then judge it.
# Usage: powershell -File run_route_b.ps1 NAME
param([string]$Name = "try1", [string]$Mode = "v1")
$root = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction"
$env:ROUTE_B_MODE = $Mode
$env:TEMP = "$root\work\05-tmp"; $env:TMP = $env:TEMP
$log = "$root\logs\05-route-b-$Name.log"
"window start $(Get-Date -Format 'HH:mm:ss')" | Out-File $log -Append -Encoding utf8
& C:\Python313\python.exe "$root\scripts\05-routes\route_b_parts.py" $Name
& C:\Python313\python.exe "$root\scripts\05-routes\eval_route.py" "$root\results\05-routes\route_b\$Name\$Name.glb" "$root\results\05-routes\route_b\$Name\eval" | Out-File "$root\logs\05-route-b-$Name-eval.log" -Encoding utf8
"window end $(Get-Date -Format 'HH:mm:ss')" | Out-File $log -Append -Encoding utf8
