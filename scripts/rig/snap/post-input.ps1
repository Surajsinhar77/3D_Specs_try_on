# Sends a mouse wheel turn or a left click to one window of a program as Windows messages
# (PostMessage), so the real mouse pointer does not move and the window is not brought to
# the front. Coordinates are SCREEN pixels as UI Automation reports them (rect=...).
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File post-input.ps1 wheel "Lens Studio" "Home" X Y NOTCHES   (negative = down)
#   powershell -NoProfile -ExecutionPolicy Bypass -File post-input.ps1 click "Lens Studio" "Home" X Y
#   powershell -NoProfile -ExecutionPolicy Bypass -File post-input.ps1 dblclick "Lens Studio" "Home" X Y
# WINDOW is the window's name as UI Automation shows it ("" = the program's main window).
# Each action is appended to logs\r7-uia.log.
param([Parameter(Mandatory = $true)][string]$Action, [Parameter(Mandatory = $true)][string]$ProcessName,
      [string]$WindowName = '', [int]$X = 0, [int]$Y = 0, [int]$Notches = -3)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class R7Post {
  [StructLayout(LayoutKind.Sequential)] public struct POINT { public int X, Y; }
  [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h, uint msg, IntPtr w, IntPtr l);
  [DllImport("user32.dll")] public static extern bool ScreenToClient(IntPtr h, ref POINT p);
  [DllImport("user32.dll")] public static extern IntPtr ChildWindowFromPointEx(IntPtr h, POINT p, uint flags);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
}
"@
# UI Automation gives physical pixels; be DPI-aware so ScreenToClient uses the same units.
[void][R7Post]::SetProcessDPIAware()
$log = "E:\hare krishna\stratup\try-ON\logs\r7-uia.log"
function Write-Log([string]$t) { $l = (Get-Date -Format "yyyy-MM-dd HH:mm:ss") + " " + $t; Write-Host $l; Add-Content -Encoding utf8 -Path $log -Value $l }
$proc = Get-Process -Name $ProcessName -ErrorAction Stop | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
$h = $proc.MainWindowHandle
if ($WindowName -eq 'main') { $WindowName = '' }
if ($WindowName) {
  $condP = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ProcessIdProperty, $proc.Id)
  $condN = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::NameProperty, $WindowName)
  $condT = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ControlTypeProperty, [System.Windows.Automation.ControlType]::Window)
  $top = [System.Windows.Automation.AutomationElement]::RootElement.FindFirst([System.Windows.Automation.TreeScope]::Children, $condP)
  $el = $top.FindFirst([System.Windows.Automation.TreeScope]::Subtree, (New-Object System.Windows.Automation.AndCondition($condN, $condT)))
  if (-not $el) { throw "no window named '$WindowName'" }
  $h = [IntPtr]$el.Current.NativeWindowHandle
}
function MakeLParam([int]$lo, [int]$hi) { return [IntPtr](($hi -shl 16) -bor ($lo -band 0xFFFF)) }
switch ($Action) {
  'wheel' {
    $delta = 120 * $Notches
    $w = [IntPtr](($delta -shl 16) -band 0xFFFFFFFF)
    if ($delta -lt 0) { $w = [IntPtr]([int64](([uint32](65536 + $delta)) -shl 16)) }
    [void][R7Post]::PostMessage($h, 0x020A, $w, (MakeLParam $X $Y))
    Write-Log "wheel $Notches notches at screen ($X,$Y) to window '$WindowName'"
  }
  { $_ -in 'click', 'dblclick' } {
    $pt = New-Object R7Post+POINT; $pt.X = $X; $pt.Y = $Y
    [void][R7Post]::ScreenToClient($h, [ref]$pt)
    $lp = MakeLParam $pt.X $pt.Y
    [void][R7Post]::PostMessage($h, 0x0200, [IntPtr]0, $lp)        # mouse move
    [void][R7Post]::PostMessage($h, 0x0201, [IntPtr]1, $lp)        # left down
    [void][R7Post]::PostMessage($h, 0x0202, [IntPtr]0, $lp)        # left up
    if ($Action -eq 'dblclick') {
      [void][R7Post]::PostMessage($h, 0x0203, [IntPtr]1, $lp)      # double click
      [void][R7Post]::PostMessage($h, 0x0202, [IntPtr]0, $lp)
    }
    Write-Log "$Action at screen ($X,$Y) = client ($($pt.X),$($pt.Y)) of window '$WindowName'"
  }
  'settext' {
    # settext: double-click the field at (X,Y), select all (Ctrl+A), type $env:R7_TEXT, press Enter.
    $pt = New-Object R7Post+POINT; $pt.X = $X; $pt.Y = $Y
    [void][R7Post]::ScreenToClient($h, [ref]$pt)
    $lp = MakeLParam $pt.X $pt.Y
    foreach ($m in @(0x0200, 0x0201, 0x0202, 0x0203, 0x0202)) { [void][R7Post]::PostMessage($h, $m, [IntPtr]$(if ($m -eq 0x0201 -or $m -eq 0x0203) { 1 } else { 0 }), $lp) }
    Start-Sleep -Milliseconds 150
    [void][R7Post]::PostMessage($h, 0x0100, [IntPtr]0x11, [IntPtr]0)   # Ctrl down
    [void][R7Post]::PostMessage($h, 0x0100, [IntPtr]0x41, [IntPtr]0)   # A down
    [void][R7Post]::PostMessage($h, 0x0101, [IntPtr]0x41, [IntPtr]0)
    [void][R7Post]::PostMessage($h, 0x0101, [IntPtr]0x11, [IntPtr]0)   # Ctrl up
    foreach ($ch in $env:R7_TEXT.ToCharArray()) { [void][R7Post]::PostMessage($h, 0x0102, [IntPtr][int]$ch, [IntPtr]0) }
    [void][R7Post]::PostMessage($h, 0x0100, [IntPtr]0x0D, [IntPtr]0)   # Enter
    [void][R7Post]::PostMessage($h, 0x0101, [IntPtr]0x0D, [IntPtr]0)
    Start-Sleep -Milliseconds 150
    Write-Log "settext '$($env:R7_TEXT)' at screen ($X,$Y)"
  }
  default { throw "unknown action $Action" }
}
