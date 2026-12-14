# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File watch-progress.ps1
# A window for the owner: every 5 seconds, what the eyewear-reconstruction research is doing.
#   - each research item's file: its size and when it last changed ("not started" if missing)
#   - the status line at the top of each file (RUNNING / FINISHED)
#   - the last 6 web pages read (from try-ON\logs\fetch-log.csv)
#   - programs running from the try-ON folder, free memory, free space on E:
# Reads only. Close the window to stop it.

$proj = Split-Path -Parent $PSScriptRoot          # ...\try-ON\eyewear-reconstruction
$root = Split-Path -Parent $proj                  # ...\try-ON
$watched = @(
    @{ Name = '1 first result (lead)';             Path = 'research\01-first-result.md' },
    @{ Name = '6 data/code/models inventory (agent)'; Path = 'research\06-inventory.md' },
    @{ Name = '3 scale and camera (lead)';         Path = 'research\03-scale-and-camera.md' },
    @{ Name = '2 input mode (lead)';               Path = 'research\02-input.md' },
    @{ Name = '4 parts map (lead)';                Path = 'research\04-parts-map.md' },
    @{ Name = '7 accuracy test (lead)';            Path = 'research\07-accuracy-test.md' },
    @{ Name = '5 two routes, small runs (agent)';  Path = 'research\05-routes.md' },
    @{ Name = '8 output + hand-over (lead)';       Path = 'research\08-output-and-handover.md' },
    @{ Name = '9 appearance (lead)';               Path = 'research\09-appearance.md' },
    @{ Name = 'DECISIONS (for the owner)';         Path = 'docs\03-DECISIONS.md' },
    @{ Name = 'checker (at the end)';              Path = 'docs\04-CHECK.md' },
    @{ Name = '6b shop frames: photos + sizes (agent)'; Path = 'research\06b-shop-frames.md' },
    @{ Name = '10 BUILD + error on shop frames (agent)'; Path = 'research\10-shop-build.md' },
    @{ Name = '11 temple fix + warnings (agent)';  Path = 'research\11-temple-warning.md' },
    @{ Name = 'data sources downloaded';           Path = 'data\SOURCES.md' }
)
$fetchLog = Join-Path $root 'logs\fetch-log.csv'
$host.UI.RawUI.WindowTitle = 'eyewear-reconstruction: research progress'

while ($true) {
    $now = Get-Date
    $out = New-Object System.Collections.Generic.List[string]
    $out.Add("eyewear-reconstruction research  " + $now.ToString('HH:mm:ss') + "  (refreshes every 5 s; close to stop)")
    $out.Add('ITEM                                    SIZE      LAST CHANGE           STATUS LINE')
    foreach ($item in $watched) {
        $full = Join-Path $proj $item.Path
        if (Test-Path -LiteralPath $full) {
            $info = Get-Item -LiteralPath $full
            $ago = [int]($now - $info.LastWriteTime).TotalSeconds
            if ($ago -lt 120) { $agoText = "$ago s ago" } else { $agoText = ("{0} min ago" -f [int]($ago / 60)) }
            $status = ''
            $line = Get-Content -LiteralPath $full -TotalCount 15 -Encoding UTF8 | Where-Object { $_ -match '^Status:' } | Select-Object -First 1
            if ($line) { $status = $line.Substring(0, [math]::Min(40, $line.Length)) }
            $out.Add(("{0,-38} {1,6:N0} KB  {2} ({3,-9})  {4}" -f $item.Name, ($info.Length / 1KB), $info.LastWriteTime.ToString('HH:mm:ss'), $agoText, $status))
        } else {
            $out.Add(("{0,-38} {1,6}     not started" -f $item.Name, '-'))
        }
    }
    $running = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue | Where-Object { ($_.Name -in 'chrome.exe', 'python.exe', 'node.exe') -and $_.CommandLine -like '*try-ON*' }
    $programText = 'none'
    if ($running) { $programText = ($running | Group-Object Name | ForEach-Object { "$($_.Name) x$($_.Count)" }) -join ', ' }
    $os = Get-CimInstance Win32_OperatingSystem -ErrorAction SilentlyContinue
    $mem = ''
    if ($os) { $mem = ("free memory {0:N0} MB" -f ($os.FreePhysicalMemory / 1KB)) }
    $e = Get-PSDrive E -ErrorAction SilentlyContinue
    $disk = ''
    if ($e) { $disk = ("E: free {0:N2} GB" -f ($e.Free / 1GB)) }
    $out.Add('')
    $out.Add("programs from try-ON: $programText    $mem    $disk")
    if (Test-Path -LiteralPath $fetchLog) {
        $out.Add('LAST 6 WEB PAGES READ')
        foreach ($row in (Get-Content -LiteralPath $fetchLog -Tail 6 -Encoding UTF8)) {
            $parts = $row.Split(',')
            if ($parts.Count -ge 2) {
                $u = $parts[1].Trim('"')
                $out.Add(("  {0}  {1}" -f $parts[0].Trim('"').Substring([math]::Max(0, $parts[0].Trim('"').Length - 8)), $u.Substring(0, [math]::Min(95, $u.Length))))
            }
        }
    }
    Clear-Host
    $out | ForEach-Object { Write-Host $_ }
    Start-Sleep -Seconds 5
}
