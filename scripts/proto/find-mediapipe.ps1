# Usage: powershell -NoProfile -File find-mediapipe.ps1 [-Seconds 420]
# Rule 23 check before downloading MediaPipe files (r17, 2026-12-11): lists every file or folder
# on E:, D: and C: (all of C: except the Windows folder) whose name contains one of:
#   face_landmarker, hand_landmarker, tasks-vision, tasks_vision, vision_wasm, vision_bundle,
#   mediapipe
# Reads only. Stops after -Seconds and says how far it got.
# Log: logs\find-mediapipe-<time>.txt inside the project; a progress line every 10 s.
param([int]$Seconds = 420)

$project = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$logDir = Join-Path $project 'logs'
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$logFile = Join-Path $logDir "find-mediapipe-$stamp.txt"

$roots = @('E:\', 'D:\', 'C:\')
$skipFolders = @('$Recycle.Bin', 'System Volume Information', 'Windows', 'WinSxS', 'claude-config', '.git')
$words = @('face_landmarker', 'hand_landmarker', 'tasks-vision', 'tasks_vision', 'vision_wasm', 'vision_bundle', 'mediapipe')

"started $stamp; roots $($roots -join ', '); skipped folder names $($skipFolders -join ', ')" | Set-Content -LiteralPath $logFile -Encoding UTF8
"names $($words -join ' ')" | Add-Content -LiteralPath $logFile -Encoding UTF8

$clock = [System.Diagnostics.Stopwatch]::StartNew()
$lastNote = 0
$foldersSeen = 0
$found = 0
$stack = New-Object System.Collections.Generic.Stack[string]
for ($i = $roots.Count - 1; $i -ge 0; $i--) { if (Test-Path -LiteralPath $roots[$i]) { $stack.Push($roots[$i]) } }
$stoppedEarly = $false

while ($stack.Count -gt 0) {
    if ($clock.Elapsed.TotalSeconds -gt $Seconds) { $stoppedEarly = $true; break }
    if ($clock.Elapsed.TotalSeconds - $lastNote -ge 10) {
        $lastNote = [math]::Floor($clock.Elapsed.TotalSeconds)
        $line = "progress {0} s: folders read {1}, matches {2}, now in {3}" -f $lastNote, $foldersSeen, $found, $stack.Peek()
        Write-Host $line
        $line | Add-Content -LiteralPath $logFile -Encoding UTF8
    }
    $folder = $stack.Pop()
    $foldersSeen++
    try {
        foreach ($sub in [System.IO.Directory]::EnumerateDirectories($folder)) {
            $name = [System.IO.Path]::GetFileName($sub)
            if ($skipFolders -notcontains $name) { $stack.Push($sub) }
            $lowerSub = $name.ToLowerInvariant()
            foreach ($w in $words) {
                if ($lowerSub.Contains($w)) {
                    $found++
                    ("folder {0}" -f $sub) | Add-Content -LiteralPath $logFile -Encoding UTF8
                    break
                }
            }
        }
        foreach ($file in [System.IO.Directory]::EnumerateFiles($folder)) {
            $lower = [System.IO.Path]::GetFileName($file).ToLowerInvariant()
            foreach ($w in $words) {
                if ($lower.Contains($w)) {
                    $found++
                    $size = (New-Object System.IO.FileInfo $file).Length
                    ("file {0,12:N0} B  {1}" -f $size, $file) | Add-Content -LiteralPath $logFile -Encoding UTF8
                    break
                }
            }
        }
    } catch {
        # a folder that cannot be read is skipped; the count of folders read says how far we got
    }
}

$end = "end: seconds used $([math]::Round($clock.Elapsed.TotalSeconds)); folders read $foldersSeen; folders left unread $($stack.Count); stopped at the time limit: $stoppedEarly; matches $found"
Write-Host $end
$end | Add-Content -LiteralPath $logFile -Encoding UTF8
"log: $logFile"
