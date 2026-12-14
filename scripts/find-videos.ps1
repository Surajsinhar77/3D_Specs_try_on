# Usage: powershell -NoProfile -File find-videos.ps1 [-Seconds 150]
# Rule 23 check before downloading a face video: lists video files on C:, D: and E: whose
# names suggest a face (face, head, selfie, portrait, person, webcam, talking, pose), and
# counts all video files seen. Reads only. Stops after -Seconds and says how far it got.
# Writes its list to logs\find-videos-<time>.txt inside the project folder.
param([int]$Seconds = 150)

$project = Split-Path -Parent $PSScriptRoot
$logDir = Join-Path $project 'logs'
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$logFile = Join-Path $logDir "find-videos-$stamp.txt"

$roots = @('E:\', 'D:\', 'C:\Users\Lenovo')
$skipFolders = @('$Recycle.Bin', 'System Volume Information', 'Windows', 'AppData', 'node_modules', '.git', 'claude-config', 'chrome-runs')
$videoExtensions = @('.mp4', '.mov', '.avi', '.mkv', '.webm', '.y4m', '.mjpeg', '.wmv', '.m4v')
$faceWords = 'face|head|selfie|portrait|person|people|webcam|talking|pose|human|man|woman'

$clock = [System.Diagnostics.Stopwatch]::StartNew()
$videosSeen = 0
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
        }
        foreach ($file in [System.IO.Directory]::EnumerateFiles($folder)) {
            $extension = [System.IO.Path]::GetExtension($file).ToLowerInvariant()
            if ($videoExtensions -contains $extension) {
                $videosSeen++
                $fileName = [System.IO.Path]::GetFileNameWithoutExtension($file)
                if ($fileName -match $faceWords) {
                    $size = (New-Object System.IO.FileInfo $file).Length
                    $found.Add(("{0,10:N0} KB  {1}" -f ($size / 1KB), $file))
                }
            }
        }
    } catch {
        # A folder that cannot be read is skipped; the count of folders seen says how far we got.
    }
}

$lines = @()
$lines += "search started: $stamp; seconds used: $([math]::Round($clock.Elapsed.TotalSeconds))"
$lines += "roots: $($roots -join ', '); skipped folder names: $($skipFolders -join ', ')"
$lines += "folders read: $foldersSeen; folders left unread: $($stack.Count); stopped at the time limit: $stoppedEarly"
$lines += "video files seen: $videosSeen; with a face-like name: $($found.Count)"
$lines += $found
$lines | Set-Content -LiteralPath $logFile -Encoding UTF8
$lines
"log: $logFile"
