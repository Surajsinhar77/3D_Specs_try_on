# Self-test of the capture server (must already run on the port). Uses a throw-away session
# 20000101-000000 and deletes it at the end. Usage: selftest.ps1 [-Port 8795]
param([int]$Port = 8795)
Add-Type -AssemblyName System.Drawing
$base = "http://127.0.0.1:$Port"
$out = Join-Path (Split-Path (Split-Path $PSScriptRoot -Parent) -Parent) 'results\frame-capture\20000101-000000'
$results = @()
function Check($name, $ok, $detail) { $script:results += [pscustomobject]@{ test = $name; pass = $ok; detail = $detail } }

# a real JPEG made here
$bmp = New-Object System.Drawing.Bitmap 320, 240
$g = [System.Drawing.Graphics]::FromImage($bmp); $g.Clear([System.Drawing.Color]::SteelBlue); $g.Dispose()
$ms = New-Object System.IO.MemoryStream
$bmp.Save($ms, [System.Drawing.Imaging.ImageFormat]::Jpeg); $bmp.Dispose()
$jpg = $ms.ToArray()

try { $r = Invoke-WebRequest "$base/" -UseBasicParsing; Check 'page loads' ($r.StatusCode -eq 200 -and $r.Content -match 'Frame capture') "$($r.StatusCode)" } catch { Check 'page loads' $false "$_" }
try { $r = Invoke-WebRequest "$base/save?session=20000101-000000&name=001_test.jpg" -Method Post -Body $jpg -UseBasicParsing; Check 'save JPEG' ($r.StatusCode -eq 200) "$($r.StatusCode)" } catch { Check 'save JPEG' $false "$_" }
Check 'file on disk, same size' ((Test-Path "$out\001_test.jpg") -and ((Get-Item "$out\001_test.jpg").Length -eq $jpg.Length)) "$($jpg.Length) bytes"
try { $r = Invoke-WebRequest "$base/res/20000101-000000/001_test.jpg" -UseBasicParsing; Check 'read back' ($r.StatusCode -eq 200 -and $r.RawContentLength -eq $jpg.Length) "$($r.RawContentLength) bytes" } catch { Check 'read back' $false "$_" }
try { $r = Invoke-WebRequest "$base/note?session=20000101-000000" -Method Post -Body '{"test":1}' -UseBasicParsing; Check 'manifest line' ($r.StatusCode -eq 200 -and (Test-Path "$out\manifest.jsonl")) "$($r.StatusCode)" } catch { Check 'manifest line' $false "$_" }
try { $r = Invoke-WebRequest "$base/discard?session=20000101-000000&name=001_test.jpg" -Method Post -UseBasicParsing; Check 'retake moves file' ($r.StatusCode -eq 200 -and (Test-Path "$out\discarded\001_test.jpg") -and -not (Test-Path "$out\001_test.jpg")) "$($r.StatusCode)" } catch { Check 'retake moves file' $false "$_" }
foreach ($bad in @(@('bad session', "$base/save?session=..%2F..%2Fx&name=001_test.jpg"), @('bad name', "$base/save?session=20000101-000000&name=..%2F..%2Fevil.jpg"), @('not a JPEG', "$base/save?session=20000101-000000&name=002_test.jpg"))) {
    $code = 0
    try { $body = if ($bad[0] -eq 'not a JPEG') { [byte[]](1..2000 | ForEach-Object { 65 }) } else { $jpg }; $r = Invoke-WebRequest $bad[1] -Method Post -Body $body -UseBasicParsing; $code = $r.StatusCode } catch { $code = $_.Exception.Response.StatusCode.value__ }
    Check "refuses $($bad[0])" ($code -eq 403 -or $code -eq 400) "HTTP $code"
}
try { $code = 0; $r = Invoke-WebRequest "$base/res/..%2F..%2FCLAUDE.md" -UseBasicParsing; $code = $r.StatusCode } catch { $code = $_.Exception.Response.StatusCode.value__ }
Check 'refuses reading outside' ($code -eq 404) "HTTP $code"

Remove-Item -Recurse -Force $out
Check 'test session deleted' (-not (Test-Path $out)) ''
$results | Format-Table -AutoSize | Out-String -Width 160
"PASSED {0} of {1}" -f @($results | Where-Object pass).Count, $results.Count
