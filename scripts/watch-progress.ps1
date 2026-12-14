# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File watch-progress.ps1
# A window for the owner: shows, every 5 seconds, what the agents are doing.
#   - each agent's output file: its size and how long ago it last changed
#   - the last 12 web pages read (from logs\fetch-log.csv)
#   - programs running from the try-ON folder (Chrome, Python, Node, ffmpeg)
#   - free memory
# Reads only. Close the window to stop it. Kept short (about 20 lines) to fit a 1280x720 screen.

$root = Split-Path -Parent $PSScriptRoot
$watched = @(
    @{ Name = 'r1 eyewear specialists + open source'; Path = 'docs\research\r1-eyewear-specialists-and-open-source.md' },
    @{ Name = 'r2 platforms, India, retailers';       Path = 'docs\research\r2-platforms-india-retailers.md' },
    @{ Name = 'r3 pains, funding, posts';             Path = 'docs\research\r3-pains-funding-posts.md' },
    @{ Name = 'r4 how to build it';                   Path = 'docs\research\r4-how-to-build-technical-options.md' },
    @{ Name = 'test setup (rig)';                     Path = 'scripts\rig\README.md' },
    @{ Name = 'r5 hands-on test of every product';    Path = 'docs\research\r5-hands-on-every-product.md' },
    @{ Name = 'r6 speed + accuracy measurements';     Path = 'docs\research\r6-measurements.md' },
    @{ Name = 'r7 Snapchat + big platforms';          Path = 'docs\research\r7-snapchat-and-big-platforms.md' },
    @{ Name = 'checker v2 (checks r5, r6, r7)';       Path = 'docs\06-HANDS-ON-CHECK.md' },
    @{ Name = 'REPORT with evidence (writer r8)';     Path = 'docs\07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md' },
    @{ Name = 'r9 why frontier AI did not replace';   Path = 'docs\research\r9-frontier-models-vs-live-tryon.md' },
    @{ Name = 'checker v3 (checks the report)';       Path = 'docs\08-REPORT-CHECK.md' },
    @{ Name = 'r11 4D: glasses fit while face moves'; Path = 'docs\research\r11-4d-fit-while-moving.md' },
    @{ Name = 'r12a builders own records of struggles'; Path = 'docs\research\r12a-builders-own-records.md' },
    @{ Name = 'r12b developers struggles (GitHub etc)'; Path = 'docs\research\r12b-developers-struggles.md' },
    @{ Name = 'r13a hand-gesture idea: exists already?'; Path = 'docs\research\r13a-gesture-tryon-market-check.md' },
    @{ Name = 'r13b hand-gesture idea: technical';  Path = 'docs\research\r13b-gesture-tryon-technical.md' },
    @{ Name = 'r13c hand-gesture idea: users + NEXA'; Path = 'docs\research\r13c-gesture-tryon-user-value-and-nexa-lessons.md' },
    @{ Name = 'r13d hand-gesture idea: against + fit'; Path = 'docs\research\r13d-gesture-tryon-against-and-fit.md' },
    @{ Name = 'checker v4 (report sections 13-15)';  Path = 'docs\09-REPORT-CHECK-SECTIONS-13-15.md' },
    @{ Name = 'r15 TEST: hand over eyes on the rig'; Path = 'docs\research\r15-test-hand-over-eyes.md' },
    @{ Name = 'r16 4D open questions';               Path = 'docs\research\r16-4d-open-questions.md' },
    @{ Name = 'r17 BUILD: hand-gesture glasses demo'; Path = 'docs\research\r17-prototype-hand-gesture-glasses.md' },
    @{ Name = 'r18 BUILD: prototype version 3';      Path = 'docs\research\r18-prototype-v3.md' },
    @{ Name = 'r19 TEST: background preload idea';   Path = 'docs\research\r19-test-background-preload.md' },
    @{ Name = 'r20 TEST: warm-up without page freeze'; Path = 'docs\research\r20-test-warmup-without-freeze.md' },
    @{ Name = 'r21 Q3: real frame to 3D model';       Path = 'docs\research\r21-frame-to-3d.md' },
    @{ Name = 'monitor A: r21 evidence + honesty';    Path = 'docs\research\r21-monitor-a-evidence.md' },
    @{ Name = 'monitor B: r21 rules, disk, memory';   Path = 'docs\research\r21-monitor-b-rules.md' },
    @{ Name = 'r22 TEST: real frame (owner glasses)';  Path = 'docs\research\r22-real-frame-test.md' },
    @{ Name = 'monitor M22 (watches r22)';            Path = 'docs\research\r22-monitor.md' },
    @{ Name = 'r23 TEST: page stop + slow network';   Path = 'docs\research\r23-page-stop-and-slow-network.md' },
    @{ Name = 'checker';                              Path = 'docs\05-CLAIM-CHECK.md' },
    @{ Name = 'lead: existing products';              Path = 'docs\03-EXISTING-PRODUCTS.md' },
    @{ Name = 'lead: pains and solution';             Path = 'docs\04-PAINS-AND-SOLUTION.md' },
    @{ Name = 'skipped, and why';                     Path = 'docs\research\skipped-and-why.md' }
)
$fetchLog = Join-Path $root 'logs\fetch-log.csv'
$host.UI.RawUI.WindowTitle = 'try-ON: what the agents are doing'

while ($true) {
    $now = Get-Date
    $out = New-Object System.Collections.Generic.List[string]
    $out.Add("try-ON progress  " + $now.ToString('HH:mm:ss') + "  (refreshes every 5 s; close to stop)")
    $out.Add('AGENT FILES                               SIZE      LAST CHANGE')
    foreach ($item in $watched) {
        $full = Join-Path $root $item.Path
        if (Test-Path -LiteralPath $full) {
            $info = Get-Item -LiteralPath $full
            $ago = [int]($now - $info.LastWriteTime).TotalSeconds
            if ($ago -lt 120) { $agoText = "$ago s ago" } else { $agoText = ("{0} min ago" -f [int]($ago / 60)) }
            $out.Add(("{0,-40} {1,8:N0} KB  {2}  ({3})" -f $item.Name, ($info.Length / 1KB), $info.LastWriteTime.ToString('HH:mm:ss'), $agoText))
        } else {
            $out.Add(("{0,-40} {1,8}     not started" -f $item.Name, '-'))
        }
    }
    $running = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue | Where-Object { ($_.Name -in 'chrome.exe', 'python.exe', 'node.exe', 'ffmpeg.exe') -and $_.CommandLine -like '*try-ON*' }
    $programText = 'none'
    if ($running) { $programText = ($running | Group-Object Name | ForEach-Object { "$($_.Name) x$($_.Count)" }) -join ', ' }
    $os = Get-CimInstance Win32_OperatingSystem -ErrorAction SilentlyContinue
    $memoryText = ''
    if ($os) { $memoryText = ("free memory {0:N0} MB" -f ($os.FreePhysicalMemory / 1KB)) }
    $out.Add("running from try-ON: $programText    $memoryText")
    $out.Add('')
    if (Test-Path -LiteralPath $fetchLog) {
        $total = (Get-Content -LiteralPath $fetchLog | Measure-Object -Line).Lines - 1
        $out.Add("LAST 7 WEB PAGES READ (of $total so far)")
        $rows = Get-Content -LiteralPath $fetchLog -Tail 7 -Encoding UTF8
        foreach ($row in $rows) {
            $parts = $row.Split(',')
            if ($parts.Count -ge 4 -and $parts[0] -ne 'time') {
                $address = $parts[1] -replace '^https?://(www\.)?', ''
                if ($address.Length -gt 62) { $address = $address.Substring(0, 62) + '...' }
                $result = $parts[3]
                if ($result -like 'error*') { $result = 'error' }
                if ($result.Length -gt 10) { $result = $result.Substring(0, 10) }
                $out.Add(("{0}  {1,-10}  {2}" -f $parts[0].Substring(11), $result, $address))
            }
        }
    }
    Clear-Host
    $out | ForEach-Object { Write-Host $_ }
    Start-Sleep -Seconds 5
}
