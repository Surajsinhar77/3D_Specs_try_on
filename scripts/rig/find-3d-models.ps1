# Usage: powershell -NoProfile -File find-3d-models.ps1 [-Seconds 420]
# Rule 23 check before downloading a hand model (r15, 2026-12-11): lists every 3D model file
# (.glb .gltf .fbx .vrm .blend .dae .usdz) on C:, D: and E:, and marks the ones whose path
# has a hand-like word (hand, finger, palm, arm, glove, xr, avatar, character, body, mannequin,
# rig, skin). Reads only. Stops after -Seconds and says how far it got.
# Log: logs\find-3d-models-<time>.txt; a progress line is appended every 10 s.
param([int]$Seconds = 420)

$project = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$logDir = Join-Path $project 'logs'
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$logFile = Join-Path $logDir "find-3d-models-$stamp.txt"

$roots = @('E:\', 'D:\', 'C:\')
$skipFolders = @('$Recycle.Bin', 'System Volume Information', 'Windows', 'WinSxS', 'claude-config', 'chrome-runs', '.git')
$exts = @('.glb', '.gltf', '.fbx', '.vrm', '.blend', '.dae', '.usdz')
$words = @('hand', 'finger', 'palm', 'arm', 'glove', 'xr', 'avatar', 'character', 'body', 'mannequin', 'rig', 'skin')

"started $stamp; roots $($roots -join ', '); skipped folder names $($skipFolders -join ', ')" | Set-Content -LiteralPath $logFile -Encoding UTF8
"extensions $($exts -join ' ')" | Add-Content -LiteralPath $logFile -Encoding UTF8

$clock = [System.Diagnostics.Stopwatch]::StartNew()
$lastNote = 0
$foldersSeen = 0
$found = 0
$handLike = 0
$stack = New-Object System.Collections.Generic.Stack[string]
for ($i = $roots.Count - 1; $i -ge 0; $i--) { if (Test-Path -LiteralPath $roots[$i]) { $stack.Push($roots[$i]) } }
$stoppedEarly = $false

while ($stack.Count -gt 0) {
    if ($clock.Elapsed.TotalSeconds -gt $Seconds) { $stoppedEarly = $true; break }
    if ($clock.Elapsed.TotalSeconds - $lastNote -ge 10) {
        $lastNote = [math]::Floor($clock.Elapsed.TotalSeconds)
        $line = "progress {0} s: folders read {1}, model files {2} (hand-like {3}), now in {4}" -f $lastNote, $foldersSeen, $found, $handLike, $stack.Peek()
        Write-Host $line
        $line | Add-Content -LiteralPath $logFile -Encoding UTF8
    }
    $folder = $stack.Pop()
    $foldersSeen++
    try {
        foreach ($sub in [System.IO.Directory]::EnumerateDirectories($folder)) {
            $name = [System.IO.Path]::GetFileName($sub)
            if ($skipFolders -notcontains $name) { $stack.Push($sub) }
        }
        foreach ($file in [System.IO.Directory]::EnumerateFiles($folder)) {
            $ext = [System.IO.Path]::GetExtension($file).ToLowerInvariant()
            if ($exts -contains $ext) {
                $found++
                $lower = $file.ToLowerInvariant()
                $mark = '     '
                foreach ($w in $words) { if ($lower.Contains($w)) { $mark = 'HAND?'; $handLike++; break } }
                $size = (New-Object System.IO.FileInfo $file).Length
                ("{0} {1,12:N0} B  {2}" -f $mark, $size, $file) | Add-Content -LiteralPath $logFile -Encoding UTF8
            }
        }
    } catch {
        # a folder that cannot be read is skipped; the count of folders read says how far we got
    }
}

$end = "end: seconds used $([math]::Round($clock.Elapsed.TotalSeconds)); folders read $foldersSeen; folders left unread $($stack.Count); stopped at the time limit: $stoppedEarly; model files $found; hand-like paths $handLike"
Write-Host $end
$end | Add-Content -LiteralPath $logFile -Encoding UTF8
"log: $logFile"
