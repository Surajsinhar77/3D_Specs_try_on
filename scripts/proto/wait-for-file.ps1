# r18: wait quietly until a file exists (for example the last run's summary.json of a batch), then
# print the time. Reads no log file (reading a batch log while the batch writes to it lost lines
# at 14:51, r18 write-up 5.0d). One waiter per job. Usage:
#   powershell -NoProfile -File scripts\proto\wait-for-file.ps1 -Path <file> [-TimeoutS 1200]
param([Parameter(Mandatory = $true)][string]$Path, [int]$TimeoutS = 1200)
$t0 = Get-Date
while (((Get-Date) - $t0).TotalSeconds -lt $TimeoutS) {
    if (Test-Path -LiteralPath $Path) { "found $Path at $(Get-Date -Format 'HH:mm:ss')"; exit 0 }
    Start-Sleep -Seconds 10
}
"timeout after $TimeoutS s waiting for $Path"
exit 1
