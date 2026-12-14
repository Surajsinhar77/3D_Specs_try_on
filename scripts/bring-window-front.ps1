# Usage: powershell -NoProfile -File bring-window-front.ps1 -Title "<window title>" [-Maximize]
# Brings a window the owner should watch to the front: finds it by its title, minimises it,
# restores it and asks Windows to put it in front. Changes nothing else.
param([Parameter(Mandatory = $true)][string]$Title, [switch]$Maximize)

Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class TryOnWindowHelper {
    [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr handle, int command);
    [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr handle);
    [DllImport("user32.dll")] public static extern bool BringWindowToTop(IntPtr handle);
}
"@

$target = Get-Process | Where-Object { $_.MainWindowTitle -eq $Title } | Select-Object -First 1
if (-not $target) { "no window with the title: $Title"; exit 1 }
$handle = $target.MainWindowHandle
[void][TryOnWindowHelper]::ShowWindow($handle, 6)   # 6 = minimise
Start-Sleep -Milliseconds 300
if ($Maximize) {
    [void][TryOnWindowHelper]::ShowWindow($handle, 3)   # 3 = maximise, so the whole text fits the screen
} else {
    [void][TryOnWindowHelper]::ShowWindow($handle, 9)   # 9 = restore
}
[void][TryOnWindowHelper]::BringWindowToTop($handle)
$inFront = [TryOnWindowHelper]::SetForegroundWindow($handle)
"window: $($target.Name) (id $($target.Id)); put in front: $inFront"
