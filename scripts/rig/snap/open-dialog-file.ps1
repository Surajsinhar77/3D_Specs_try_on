# Fills the file name in a program's standard Windows "Open" dialog and presses Open, with
# Win32 messages (WM_SETTEXT to the name box, BM_CLICK to the Open button), found through
# UI Automation. Nothing is moved on screen.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File open-dialog-file.ps1 "PROCESS" "FULL_PATH"
param([Parameter(Mandatory = $true)][string]$ProcessName, [Parameter(Mandatory = $true)][string]$FilePath)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class R7Dlg {
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern IntPtr SendMessage(IntPtr h, uint msg, IntPtr w, string l);
  [DllImport("user32.dll")] public static extern IntPtr SendMessage(IntPtr h, uint msg, IntPtr w, IntPtr l);
}
"@
if (-not (Test-Path $FilePath)) { throw "no such file: $FilePath" }
$proc = Get-Process -Name $ProcessName | Select-Object -First 1
$condP = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ProcessIdProperty, $proc.Id)
$top = [System.Windows.Automation.AutomationElement]::RootElement.FindFirst([System.Windows.Automation.TreeScope]::Children, $condP)
$condDlg = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ClassNameProperty, '#32770')
$dlg = $top.FindFirst([System.Windows.Automation.TreeScope]::Subtree, $condDlg)
if (-not $dlg) { throw "no Open dialog" }
$condEdit = New-Object System.Windows.Automation.AndCondition(
  (New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::AutomationIdProperty, '1148')),
  (New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ClassNameProperty, 'Edit')))
$edit = $dlg.FindFirst([System.Windows.Automation.TreeScope]::Subtree, $condEdit)
$condBtn = New-Object System.Windows.Automation.AndCondition(
  (New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::AutomationIdProperty, '1')),
  (New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ClassNameProperty, 'Button')))
$btn = $dlg.FindFirst([System.Windows.Automation.TreeScope]::Subtree, $condBtn)
if (-not $edit -or -not $btn) { throw "name box or Open button not found" }
[void][R7Dlg]::SendMessage([IntPtr]$edit.Current.NativeWindowHandle, 0x000C, [IntPtr]0, $FilePath)   # WM_SETTEXT
Start-Sleep -Milliseconds 300
[void][R7Dlg]::SendMessage([IntPtr]$btn.Current.NativeWindowHandle, 0x00F5, [IntPtr]0, [IntPtr]0)    # BM_CLICK
Write-Host ((Get-Date -Format "HH:mm:ss") + " Open dialog: set name and pressed Open: $FilePath")
Add-Content -Encoding utf8 -Path "E:\hare krishna\stratup\try-ON\logs\r7-uia.log" -Value ((Get-Date -Format "yyyy-MM-dd HH:mm:ss") + " open-dialog-file $FilePath")
