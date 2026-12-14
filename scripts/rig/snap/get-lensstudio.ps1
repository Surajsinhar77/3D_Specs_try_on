# Downloads the Lens Studio 5.25.2 Windows installer into work\downloads\lensstudio\, in a
# visible window with curl's progress bar. The owner agreed to the Lens Studio licence
# (2026-12-11 02:50, via the lead); the agreement box was ticked on lensstudio.com/download
# at 02:51:35. This asks Snap's download service for the link the same way the page's
# button does (eula: true), then downloads it.
# The link is a signed address valid for 10 minutes; it is NOT written to any file.
# Log: logs\r7-lensstudio-download.log (ends with a line "RESULT ...").
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File scripts\rig\snap\get-lensstudio.ps1
$ErrorActionPreference = 'Stop'
$project = "E:\hare krishna\stratup\try-ON"
$dir = Join-Path $project "work\downloads\lensstudio"
$log = Join-Path $project "logs\r7-lensstudio-download.log"
$file = Join-Path $dir "Lens_Studio_5.25.2_win_setup.exe"
New-Item -ItemType Directory -Force $dir | Out-Null
function Write-Log([string]$text) {
  $line = (Get-Date -Format "yyyy-MM-dd HH:mm:ss") + " " + $text
  Write-Host $line
  Add-Content -Encoding utf8 -Path $log -Value $line
}
try {
  if ($env:LS_URL) {
    # Given by get-lensstudio-link.js, which asked from inside the Chrome page (a direct
    # request from PowerShell got HTTP 503 at 02:52:29).
    Write-Log "start: link handed over from the Chrome page"
    $url = [string]$env:LS_URL
  } else {
    Write-Log "start: asking lensstudio.com/_api/ls-download for the Windows 5.25.2 link (eula: true)"
    $body = '{"eula":true,"platform":"WINDOWS","version":"5.25.2","locale":"en-US","country":"US"}'
    $answer = Invoke-RestMethod -Method Post -Uri "https://lensstudio.com/_api/ls-download" -ContentType "application/json" -Body $body
    $url = [string]$answer.url
  }
  if (-not $url.StartsWith("https://")) { throw "no link in the answer" }
  $shown = $url.Split('?')[0]
  Write-Log "link received: $shown (signed part not logged)"
  $head = Invoke-WebRequest -Method Head -Uri $url -UseBasicParsing
  $bytes = [int64]$head.Headers['Content-Length']
  $freeE = (Get-PSDrive E).Free
  Write-Log ("size: {0:N0} bytes ({1:N1} MB); free on E: {2:N1} GB" -f $bytes, ($bytes / 1MB), ($freeE / 1GB))
  if ($bytes -gt ($freeE - 6GB)) { throw "not enough free space on E: (keeping 6 GB free)" }
  Write-Log "downloading to $file"
  & curl.exe -L --fail --progress-bar -o $file $url
  if ($LASTEXITCODE -ne 0) { throw "curl exit code $LASTEXITCODE" }
  $got = (Get-Item $file).Length
  Write-Log ("downloaded: {0:N0} bytes" -f $got)
  if ($got -ne $bytes) { throw "size differs from the server's ($bytes)" }
  $hash = (Get-FileHash -Algorithm SHA256 $file).Hash
  Write-Log "sha256: $hash"
  $sig = Get-AuthenticodeSignature $file
  Write-Log ("signature: {0}; signer: {1}" -f $sig.Status, $sig.SignerCertificate.Subject)
  Write-Log "RESULT OK"
} catch {
  Write-Log ("RESULT FAILED: " + $_.Exception.Message)
}
