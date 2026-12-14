# r18: wait (quietly) until the newest log file matching a name pattern contains a text, then
# print its last lines. One waiter per job. Usage:
#   powershell -NoProfile -File scripts\proto\wait-for-log.ps1 -Pattern 'proto-tests-v3-design-*.log' -Text 'finished' [-TimeoutS 900]
param([Parameter(Mandatory = $true)][string]$Pattern, [Parameter(Mandatory = $true)][string]$Text, [int]$TimeoutS = 900)
$logs = Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) 'logs'
$t0 = Get-Date
while (((Get-Date) - $t0).TotalSeconds -lt $TimeoutS) {
    $f = Get-ChildItem -LiteralPath $logs -Filter $Pattern -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    if ($f -and (Select-String -LiteralPath $f.FullName -SimpleMatch $Text -Quiet)) {
        "found '$Text' in $($f.Name) at $(Get-Date -Format 'HH:mm:ss')"
        Get-Content -LiteralPath $f.FullName -Tail 12
        exit 0
    }
    Start-Sleep -Seconds 10
}
"timeout after $TimeoutS s waiting for '$Text' in $Pattern"
exit 1
