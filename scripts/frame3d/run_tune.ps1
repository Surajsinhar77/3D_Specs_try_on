# r21: run tune.py in a visible window with a log (jobs longer than ~3 minutes).
# Usage: run_tune.ps1 -Method m2 -Script m2_visual_hull.py -Label smooth12 -Params '{"SMOOTH": 1.2}' -Frames T1,T2,T3 -Conditions clean
param([string]$Method, [string]$Script, [string]$Label, [string]$Params, [string]$Frames = 'T1,T2,T3', [string]$Conditions = 'clean,degraded')
$p = 'E:\hare krishna\stratup\try-ON'
$env:TEMP = "$p\work\frame3d-tmp"; $env:TMP = $env:TEMP; $env:PYTHONUNBUFFERED = '1'
$log = "$p\logs\r21-tune-$Method-$Label-$(Get-Date -Format 'HHmmss').log"   # new name per run (19:18: an earlier log was overwritten)
"start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $Method $Label $Params $Frames $Conditions" | Tee-Object -FilePath $log
& C:\Python313\python.exe "$p\scripts\frame3d\tune.py" $Method $Script $Label $Params $Frames $Conditions 2>&1 | Tee-Object -FilePath $log -Append
"done $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log -Append
