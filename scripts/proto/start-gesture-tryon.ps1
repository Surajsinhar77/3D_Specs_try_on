# Start the hand-gesture glasses prototype (r17, 2026-12-11) and open it in the browser.
#
# Usage (from the project folder):
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\proto\start-gesture-tryon.ps1
# Then, if the browser does not open by itself, open:  http://127.0.0.1:8792/
#
# It starts the small local server (scripts\proto\serve.js, port 8792) in its own window,
# unless it is already running, waits until it answers, and opens the page in the default
# browser. Close the server window to stop it. Nothing is sent anywhere: the camera picture
# stays in the browser on this PC.
$project = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$url = 'http://127.0.0.1:8792/'

function Test-ProtoServer {
    try {
        $r = Invoke-WebRequest -Uri ($url + 'app/index.html') -UseBasicParsing -TimeoutSec 2
        return $r.StatusCode -eq 200
    } catch { return $false }
}

if (Test-ProtoServer) {
    Write-Host "The prototype server is already running."
} else {
    $serve = Join-Path $project 'scripts\proto\serve.js'
    # node's error output and its exit code go to logs\proto-server-exit.log (on 2026-12-11 the
    # server stopped twice within a minute of starting, with no message seen; cause not found)
    $exitLog = Join-Path $project 'logs\proto-server-exit.log'
    $cmdline = "`$host.UI.RawUI.WindowTitle = 'try-ON gesture prototype server (port 8792)'; & 'C:\Program Files\nodejs\node.exe' '$serve' 2>> '$exitLog'; ('node exited with code ' + `$LASTEXITCODE + ' at ' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')) | Out-File -Append -Encoding utf8 '$exitLog'"
    Start-Process -FilePath 'powershell.exe' -ArgumentList '-NoExit', '-NoProfile', '-Command', $cmdline -WorkingDirectory $project
    Write-Host "Starting the prototype server..."
    $ok = $false
    for ($i = 0; $i -lt 40; $i++) {
        Start-Sleep -Milliseconds 250
        if (Test-ProtoServer) { $ok = $true; break }
    }
    if (-not $ok) { Write-Host "The server did not answer in 10 s. See logs\proto-server.log"; exit 1 }
}
if ($env:PROTO_NO_BROWSER -eq '1') { Write-Host "Server ready at $url (browser not opened)"; exit 0 }
Write-Host "Opening $url"
Start-Process $url
