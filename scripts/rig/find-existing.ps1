# Usage: powershell -NoProfile -File find-existing.ps1 [-Seconds 170] [-Names a,b,c]
# Rule 23 check before a download: lists files on C:, D: and E: whose names match any of
# the given words (case ignored). Reads only. Stops after -Seconds and says how far it got.
# Default words: the three.js library files and the Lee Perry-Smith head scan.
# Writes its list to logs\find-existing-<time>.txt inside the project folder.
param(
    [int]$Seconds = 170,
    [string[]]$Names = @('three.module.js', 'three.module.min.js', 'three.min.js', 'three.core.js', 'LeePerrySmith', 'GLTFLoader.js')
)

$project = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$logDir = Join-Path $project 'logs'
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$logFile = Join-Path $logDir "find-existing-$stamp.txt"

$roots = @('E:\', 'D:\', 'C:\Users', 'C:\Program Files', 'C:\Program Files (x86)', 'C:\Python313')
$skipFolders = @('$Recycle.Bin', 'System Volume Information', 'claude-config', 'chrome-runs', '.git')
$lowerNames = $Names | ForEach-Object { $_.ToLowerInvariant() }

$clock = [System.Diagnostics.Stopwatch]::StartNew()
$foldersSeen = 0
$found = New-Object System.Collections.Generic.List[string]
$stack = New-Object System.Collections.Generic.Stack[string]
foreach ($root in $roots) { if (Test-Path -LiteralPath $root) { $stack.Push($root) } }
$stoppedEarly = $false

while ($stack.Count -gt 0) {
    if ($clock.Elapsed.TotalSeconds -gt $Seconds) { $stoppedEarly = $true; break }
    $folder = $stack.Pop()
    $foldersSeen++
    try {
        foreach ($sub in [System.IO.Directory]::EnumerateDirectories($folder)) {
            $name = [System.IO.Path]::GetFileName($sub)
            if ($skipFolders -notcontains $name) { $stack.Push($sub) }
            $lowerSub = $name.ToLowerInvariant()
            foreach ($word in $lowerNames) {
                if ($lowerSub.Contains($word)) { $found.Add(("    folder  {0}" -f $sub)); break }
            }
        }
        foreach ($file in [System.IO.Directory]::EnumerateFiles($folder)) {
            $fileName = [System.IO.Path]::GetFileName($file).ToLowerInvariant()
            foreach ($word in $lowerNames) {
                if ($fileName.Contains($word)) {
                    $size = (New-Object System.IO.FileInfo $file).Length
                    $found.Add(("{0,10:N0} KB  {1}" -f ($size / 1KB), $file))
                    break
                }
            }
        }
    } catch {
        # A folder that cannot be read is skipped; the count of folders seen says how far we got.
    }
}

$lines = @()
$lines += "search started: $stamp; seconds used: $([math]::Round($clock.Elapsed.TotalSeconds))"
$lines += "names: $($Names -join ', ')"
$lines += "roots: $($roots -join ', '); skipped folder names: $($skipFolders -join ', ')"
$lines += "folders read: $foldersSeen; folders left unread: $($stack.Count); stopped at the time limit: $stoppedEarly"
$lines += "matches: $($found.Count)"
$lines += $found
$lines | Set-Content -LiteralPath $logFile -Encoding UTF8
$lines | Select-Object -First 80
"log: $logFile"
