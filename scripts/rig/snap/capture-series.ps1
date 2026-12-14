# Captures one region of a program's main window again and again (PrintWindow, so the window
# need not be in front), for a timed series of a preview panel.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File capture-series.ps1 PROCESS OUT_DIR COUNT INTERVAL_MS X Y W H
#   OUT_DIR under results\rig\ ; X Y W H = region inside the window, in physical pixels.
# Writes OUT_DIR\cNN.png and OUT_DIR\captures.txt (name, clock time, ms since first).
param([string]$ProcessName, [string]$OutDir, [int]$Count = 24, [int]$IntervalMs = 1500,
      [int]$RegX = 1238, [int]$RegY = 515, [int]$RegW = 304, [int]$RegH = 232)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class R7Ser {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
}
"@
[void][R7Ser]::SetProcessDPIAware()
$dir = Join-Path "E:\hare krishna\stratup\try-ON\results\rig" $OutDir
New-Item -ItemType Directory -Force $dir | Out-Null
$proc = Get-Process -Name $ProcessName | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
$h = $proc.MainWindowHandle
$r = New-Object R7Ser+RECT
[void][R7Ser]::GetWindowRect($h, [ref]$r)
$ww = $r.Right - $r.Left; $wh = $r.Bottom - $r.Top
$sw = [Diagnostics.Stopwatch]::StartNew()
for ($i = 0; $i -lt $Count; $i++) {
  $due = $i * $IntervalMs
  $wait = $due - $sw.ElapsedMilliseconds
  if ($wait -gt 0) { Start-Sleep -Milliseconds $wait }
  $t = $sw.ElapsedMilliseconds
  $bmp = New-Object System.Drawing.Bitmap $ww, $wh
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $hdc = $g.GetHdc(); [void][R7Ser]::PrintWindow($h, $hdc, 2); $g.ReleaseHdc($hdc); $g.Dispose()
  if ($i -eq 0) { Write-Host "window $ww x $wh" }
  $crop = New-Object System.Drawing.Bitmap $RegW, $RegH
  $g2 = [System.Drawing.Graphics]::FromImage($crop)
  $g2.DrawImage($bmp, (New-Object System.Drawing.Rectangle 0, 0, $RegW, $RegH), (New-Object System.Drawing.Rectangle $RegX, $RegY, $RegW, $RegH), [System.Drawing.GraphicsUnit]::Pixel)
  $g2.Dispose()
  $name = 'c{0:D2}.png' -f $i
  $crop.Save((Join-Path $dir $name), [System.Drawing.Imaging.ImageFormat]::Png)
  $crop.Dispose(); $bmp.Dispose()
  Add-Content -Encoding utf8 -Path (Join-Path $dir 'captures.txt') -Value ("{0}`t{1}`t{2}" -f $name, (Get-Date -Format 'HH:mm:ss.fff'), $t)
}
Write-Host ("{0} captures in {1:N1} s -> {2}" -f $Count, ($sw.ElapsedMilliseconds / 1000), $dir)
