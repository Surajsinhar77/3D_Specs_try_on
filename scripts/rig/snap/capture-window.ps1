# Saves a picture of one program's main window (only that window, not the screen) with the
# Windows PrintWindow call, without bringing it to the front or moving it.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File scripts\rig\snap\capture-window.ps1 PROCESS_NAME OUT_PNG
#   PROCESS_NAME e.g. "Lens Studio"; OUT_PNG relative to results\rig\ (e.g. snap\ls\01_start.png)
#   optional WINDOW_NAME: capture that window of the program instead (e.g. "Home"), found by
#   UI Automation among the program's windows.
param([Parameter(Mandatory = $true)][string]$ProcessName, [Parameter(Mandatory = $true)][string]$OutPng,
      [string]$WindowName = '')
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class R7Win {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
}
"@
# The screen is scaled (150 %): without this, window sizes come back scaled down and the
# picture is cut off.
[void][R7Win]::SetProcessDPIAware()
$project = "E:\hare krishna\stratup\try-ON"
$out = Join-Path (Join-Path $project "results\rig") $OutPng
New-Item -ItemType Directory -Force (Split-Path $out) | Out-Null
$proc = Get-Process -Name $ProcessName -ErrorAction Stop | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $proc) { throw "no window for $ProcessName" }
$h = $proc.MainWindowHandle
if ($WindowName) {
  Add-Type -AssemblyName UIAutomationClient
  Add-Type -AssemblyName UIAutomationTypes
  $condP = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ProcessIdProperty, $proc.Id)
  $condN = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::NameProperty, $WindowName)
  $condT = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ControlTypeProperty, [System.Windows.Automation.ControlType]::Window)
  $all = New-Object System.Windows.Automation.AndCondition($condN, $condT)
  $top = [System.Windows.Automation.AutomationElement]::RootElement.FindFirst([System.Windows.Automation.TreeScope]::Children, $condP)
  $el = $top.FindFirst([System.Windows.Automation.TreeScope]::Subtree, $all)
  if (-not $el) { throw "no window named '$WindowName'" }
  $h = [IntPtr]$el.Current.NativeWindowHandle
  if ($h -eq [IntPtr]::Zero) { throw "window '$WindowName' has no own handle" }
}
if ([R7Win]::IsIconic($h)) { Write-Host "window is minimised: picture may be empty" }
$r = New-Object R7Win+RECT
[void][R7Win]::GetWindowRect($h, [ref]$r)
$w = $r.Right - $r.Left; $hgt = $r.Bottom - $r.Top
$bmp = New-Object System.Drawing.Bitmap $w, $hgt
$g = [System.Drawing.Graphics]::FromImage($bmp)
$hdc = $g.GetHdc()
$ok = [R7Win]::PrintWindow($h, $hdc, 2)   # 2 = PW_RENDERFULLCONTENT (needed for GPU-drawn windows)
$g.ReleaseHdc($hdc); $g.Dispose()
$bmp.Save($out, [System.Drawing.Imaging.ImageFormat]::Png); $bmp.Dispose()
Write-Host ("{0} window '{1}' {2}x{3} at ({4},{5}) PrintWindow={6} -> {7}" -f (Get-Date -Format "HH:mm:ss"), $proc.MainWindowTitle, $w, $hgt, $r.Left, $r.Top, $ok, $out)
