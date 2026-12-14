# Starts the frame-capture tool: the local server in its own window, then the page in Chrome.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File start-capture.ps1 [-Port 8795]
# Photos are saved in results\frame-capture\<date-time>\ of this project; the server log is
# logs\capture-server.log. Close the server window to stop the server.
param([int]$Port = 8795)

$here = $PSScriptRoot
$node = 'C:\Program Files\nodejs\node.exe'
$server = Join-Path $here 'server.js'
$url = "http://127.0.0.1:$Port/"

function Test-CaptureServer {
    try { return ((Invoke-WebRequest $url -UseBasicParsing -TimeoutSec 2).Content -match 'Frame capture') } catch { return $false }
}

if (-not (Test-CaptureServer)) {
    $cmd = "`$host.UI.RawUI.WindowTitle = 'try-ON frame capture server (close to stop)'; & '$node' '$server' $Port"
    Start-Process powershell -ArgumentList '-NoProfile', '-Command', $cmd
    for ($i = 0; $i -lt 20; $i++) {
        Start-Sleep -Milliseconds 400
        if (Test-CaptureServer) { break }
    }
}
if (-not (Test-CaptureServer)) {
    Write-Host "The server did not answer on $url. See logs\capture-server.log."
    exit 1
}

$chrome = @("$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
            "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
            "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe") | Where-Object { Test-Path $_ } | Select-Object -First 1
if ($chrome) { Start-Process $chrome -ArgumentList $url } else { Start-Process $url }
Write-Host "Capture page opened: $url"
