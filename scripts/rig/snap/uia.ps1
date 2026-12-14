# Windows UI Automation helper for one program's window: list its controls, press a button or
# menu item by name, or type into a field, without moving the mouse or bringing the window
# to the front (where the program supports UI Automation patterns).
# Usage (from anywhere):
#   powershell -NoProfile -ExecutionPolicy Bypass -File uia.ps1 dump    "Lens Studio" [DEPTH] [FILTER]
#   powershell -NoProfile -ExecutionPolicy Bypass -File uia.ps1 invoke  "Lens Studio" "NAME" [INDEX]
#   powershell -NoProfile -ExecutionPolicy Bypass -File uia.ps1 expand  "Lens Studio" "NAME" [INDEX]
#   powershell -NoProfile -ExecutionPolicy Bypass -File uia.ps1 setvalue "Lens Studio" "NAME" "VALUE" [INDEX]
# NAME is matched exactly against the control's Name. INDEX picks among several matches (0 = first).
# Every action is appended to logs\r7-uia.log.
param([Parameter(Mandatory = $true)][string]$Action, [Parameter(Mandatory = $true)][string]$ProcessName,
      [string]$Arg1 = '', [string]$Arg2 = '', [string]$Arg3 = '')
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
$log = "E:\hare krishna\stratup\try-ON\logs\r7-uia.log"
function Write-Log([string]$t) { $l = (Get-Date -Format "yyyy-MM-dd HH:mm:ss") + " " + $t; Write-Host $l; Add-Content -Encoding utf8 -Path $log -Value $l }
$procs = Get-Process -Name $ProcessName -ErrorAction Stop
$roots = @()
foreach ($p in $procs) {
  $cond = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ProcessIdProperty, $p.Id)
  $found = [System.Windows.Automation.AutomationElement]::RootElement.FindAll([System.Windows.Automation.TreeScope]::Children, $cond)
  foreach ($f in $found) { $roots += $f }
}
if ($roots.Count -eq 0) { throw "no top-level window for $ProcessName" }
$walker = [System.Windows.Automation.TreeWalker]::ControlViewWalker
function Show-Tree($el, [int]$depth, [int]$max, [string]$filter, [string]$indent) {
  if ($depth -gt $max) { return }
  $c = $el.Current
  $line = "{0}{1} '{2}' id='{3}' class='{4}' rect={5}" -f $indent, $c.ControlType.ProgrammaticName.Replace('ControlType.', ''), $c.Name, $c.AutomationId, $c.ClassName, $c.BoundingRectangle
  if (-not $filter -or $line -match $filter) { Write-Host $line }
  $child = $walker.GetFirstChild($el)
  while ($child -ne $null) { Show-Tree $child ($depth + 1) $max $filter ($indent + '  '); $child = $walker.GetNextSibling($child) }
}
function Find-ByName([string]$name, [int]$index) {
  # "class:XYZ" matches the control's class name instead of its Name.
  if ($name.StartsWith('id:')) {
    $cond = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::AutomationIdProperty, $name.Substring(3))
  } elseif ($name.StartsWith('class:')) {
    $cond = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ClassNameProperty, $name.Substring(6))
  } else {
    $cond = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::NameProperty, $name)
  }
  $all = @()
  foreach ($r in $roots) { foreach ($e in $r.FindAll([System.Windows.Automation.TreeScope]::Subtree, $cond)) { $all += $e } }
  if ($all.Count -le $index) { throw "found $($all.Count) controls named '$name'" }
  return $all[$index]
}
switch ($Action) {
  'dump' {
    $max = if ($Arg1) { [int]$Arg1 } else { 4 }
    foreach ($r in $roots) { Show-Tree $r 0 $max $Arg2 '' }
  }
  'invoke' {
    $idx = if ($Arg2) { [int]$Arg2 } else { 0 }
    $e = Find-ByName $Arg1 $idx
    $pat = $null
    if ($e.TryGetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern, [ref]$pat)) { $pat.Invoke(); Write-Log "invoke '$Arg1' [$idx]: done (Invoke)" }
    elseif ($e.TryGetCurrentPattern([System.Windows.Automation.TogglePattern]::Pattern, [ref]$pat)) { $pat.Toggle(); Write-Log "invoke '$Arg1' [$idx]: done (Toggle)" }
    elseif ($e.TryGetCurrentPattern([System.Windows.Automation.SelectionItemPattern]::Pattern, [ref]$pat)) { $pat.Select(); Write-Log "invoke '$Arg1' [$idx]: done (Select)" }
    else { Write-Log "invoke '$Arg1' [$idx]: no invoke/toggle/select pattern" }
  }
  'expand' {
    $idx = if ($Arg2) { [int]$Arg2 } else { 0 }
    $e = Find-ByName $Arg1 $idx
    $pat = $null
    if ($e.TryGetCurrentPattern([System.Windows.Automation.ExpandCollapsePattern]::Pattern, [ref]$pat)) { $pat.Expand(); Write-Log "expand '$Arg1' [$idx]: done" }
    else { Write-Log "expand '$Arg1' [$idx]: no expand pattern" }
  }
  'setvalue' {
    $idx = if ($Arg3) { [int]$Arg3 } else { 0 }
    $e = Find-ByName $Arg1 $idx
    $pat = $null
    if ($e.TryGetCurrentPattern([System.Windows.Automation.ValuePattern]::Pattern, [ref]$pat)) { $pat.SetValue($Arg2); Write-Log "setvalue '$Arg1' [$idx] = '$Arg2': done" }
    else { Write-Log "setvalue '$Arg1' [$idx]: no value pattern" }
  }
  'closewin' {
    # closewin WINDOW_NAME: close one of the program's windows (e.g. a dialog) by its WindowPattern.
    $e = Find-ByName $Arg1 0
    $pat = $null
    if ($e.TryGetCurrentPattern([System.Windows.Automation.WindowPattern]::Pattern, [ref]$pat)) { $pat.Close(); Write-Log "closewin '$Arg1': done" }
    else { Write-Log "closewin '$Arg1': no window pattern" }
  }
  'texts' {
    # texts WINDOW_NAME: print every Name and Value text inside that window, for reading a dialog.
    $e = Find-ByName $Arg1 0
    foreach ($c in $e.FindAll([System.Windows.Automation.TreeScope]::Subtree, [System.Windows.Automation.Condition]::TrueCondition)) {
      $n = $c.Current.Name; $v = ''
      $pat = $null
      if ($c.TryGetCurrentPattern([System.Windows.Automation.ValuePattern]::Pattern, [ref]$pat)) { $v = $pat.Current.Value }
      # Mask long token-like runs (20+ letters/digits/-/_ without spaces) so no secret is printed.
      $n = [regex]::Replace([string]$n, '[A-Za-z0-9_\-\.=+/]{20,}', { param($m) "(hidden, $($m.Value.Length) chars)" })
      $v = [regex]::Replace([string]$v, '[A-Za-z0-9_\-\.=+/]{20,}', { param($m) "(hidden, $($m.Value.Length) chars)" })
      if ($n -or $v) { Write-Host ("{0} name='{1}' value='{2}' rect={3}" -f $c.Current.ControlType.ProgrammaticName.Replace('ControlType.', ''), $n, $v, $c.Current.BoundingRectangle) }
    }
  }
  'range' {
    # range NAME [VALUE] [INDEX]: print a slider/scroll bar's range, or set its value.
    $idx = if ($Arg3) { [int]$Arg3 } else { 0 }
    $e = Find-ByName $Arg1 $idx
    $pat = $null
    if ($e.TryGetCurrentPattern([System.Windows.Automation.RangeValuePattern]::Pattern, [ref]$pat)) {
      $c = $pat.Current
      Write-Log ("range '$Arg1' [$idx]: min {0} max {1} value {2}" -f $c.Minimum, $c.Maximum, $c.Value)
      if ($Arg2) { $pat.SetValue([double]$Arg2); Write-Log "range '$Arg1' [$idx] set to $Arg2" }
    } elseif ($e.TryGetCurrentPattern([System.Windows.Automation.ScrollPattern]::Pattern, [ref]$pat)) {
      Write-Log ("scroll '$Arg1' [$idx]: vertical {0}%" -f $pat.Current.VerticalScrollPercent)
      if ($Arg2) { $pat.SetScrollPercent(-1, [double]$Arg2); Write-Log "scroll '$Arg1' [$idx] set to $Arg2%" }
    } else { Write-Log "range '$Arg1' [$idx]: no range or scroll pattern" }
  }
  default { throw "unknown action $Action" }
}
