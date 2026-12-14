# r21: run one FROZEN method once on every judging frame (J1..J4) and condition, then evaluate.
# Usage: run_judging.ps1 -Method m1 -Script m1_parametric.py [-Frames J1,J2,J3,J4] [-Conditions clean,degraded]
# Time = wall clock of the method's process (from start, reading the photos, to the GLB written).
# Log: logs\r21-judging-<method>.log ; results: results\frame3d\<method>\judging\<condition>\<ID>.glb
param([string]$Method, [string]$Script, [string[]]$Frames = @('J1', 'J2', 'J3', 'J4'), [string[]]$Conditions = @('clean', 'degraded'))
$p = 'E:\hare krishna\stratup\try-ON'
$env:TEMP = "$p\work\frame3d-tmp"; $env:TMP = $env:TEMP; $env:PYTHONUNBUFFERED = '1'
$log = "$p\logs\r21-judging-$Method.log"
"start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') method $Method script $Script" | Tee-Object -FilePath $log -Append
foreach ($c in $Conditions) {
  foreach ($id in $Frames) {
    $out = "$p\results\frame3d\$Method\judging\$c"
    New-Item -ItemType Directory -Force $out | Out-Null
    # memory gate (lead's rule of 20:58, replacing the 19:07 one): TripoSR (m4) starts only if committed
    # memory + 4.5 GB <= commit limit - 0.5 GB; any other run only if committed <= limit - 2 GB; C: >= 1.2 GB.
    # Wait up to 10 minutes; if still not met, the run is skipped and recorded as "NOT RUN: memory".
    $okgate = $false
    for ($w = 0; $w -lt 21; $w++) {
      $o = Get-CimInstance Win32_OperatingSystem
      $lim = $o.TotalVirtualMemorySize / 1MB
      $com = ($o.TotalVirtualMemorySize - $o.FreeVirtualMemory) / 1MB
      $cfree = (Get-PSDrive C).Free / 1GB
      $need = if ($Method -eq 'm4') { $com + 4.5 -le $lim - 0.5 } else { $com -le $lim - 2 }
      "$(Get-Date -Format 'HH:mm:ss') gate $Method $id $c committed $([math]::Round($com,2)) of $([math]::Round($lim,2)) GB, C free $([math]::Round($cfree,2)) GB, free RAM $([math]::Round($o.FreePhysicalMemory/1MB,2)) GB, open: $($need -and $cfree -ge 1.2)" | Tee-Object -FilePath $log -Append
      if ($need -and $cfree -ge 1.2) { $okgate = $true; break }
      Start-Sleep -Seconds 30
    }
    if (-not $okgate) { "$Method $id $c NOT RUN: memory (gate closed for 10 min; readings above)" | Tee-Object -FilePath $log -Append; continue }
    $t0 = Get-Date
    & C:\Python313\python.exe "$p\scripts\frame3d\$Script" $id $c $out 2>&1 | Tee-Object -FilePath $log -Append
    $code = $LASTEXITCODE
    $secs = ((Get-Date) - $t0).TotalSeconds
    "$(Get-Date -Format 'HH:mm:ss') $Method $id $c exit $code wall_seconds $([math]::Round($secs,1))" | Tee-Object -FilePath $log -Append
    @{ method = $Method; id = $id; condition = $c; exit = $code; wall_seconds = $secs } | ConvertTo-Json | Out-File -Encoding utf8 "$out\$($id)_time.json"
    if ($code -eq 0 -and (Test-Path "$out\$id.glb")) {
      & "$p\scripts\frame3d\evaluate.ps1" -Id $id -Glb "$Method\judging\$c\$id.glb" -Name "$Method/judging_$c/$id" 2>&1 | Tee-Object -FilePath $log -Append
    } else {
      "$Method $id $c FAILED (no GLB) - kept on record" | Tee-Object -FilePath $log -Append
    }
  }
}
"done $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log -Append
