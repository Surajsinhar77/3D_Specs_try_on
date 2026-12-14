# Finds the Chrome tab of the capture page ("Frame capture (try-ON)...") through Windows UI
# Automation and closes ONLY that tab: it selects the tab, then presses that tab's own "Close" button.
# Other tabs and windows are not touched. Usage: close-capture-tab.ps1 [-List]  (-List: only show)
param([switch]$List)
Add-Type -AssemblyName UIAutomationClient, UIAutomationTypes
$ae = [System.Windows.Automation.AutomationElement]
$tree = [System.Windows.Automation.TreeScope]
$ct = [System.Windows.Automation.ControlType]
function Find-CaptureTabs {
    $chromeIds = @(Get-Process chrome -ErrorAction SilentlyContinue | ForEach-Object Id)
    $cond = New-Object System.Windows.Automation.PropertyCondition($ae::ControlTypeProperty, $ct::TabItem)
    $out = @()
    foreach ($w in $ae::RootElement.FindAll($tree::Children, [System.Windows.Automation.Condition]::TrueCondition)) {
        if ($chromeIds -notcontains $w.Current.ProcessId) { continue }
        foreach ($t in $w.FindAll($tree::Descendants, $cond)) { if ($t.Current.Name -like 'Frame capture (try-ON)*') { $out += $t } }
    }
    return $out
}
$found = @(Find-CaptureTabs)
"matching tabs: $($found.Count)"
$found | ForEach-Object { "  tab: " + $_.Current.Name }
if ($List -or $found.Count -eq 0) { return }
foreach ($t in $found) {
    try { $t.GetCurrentPattern([System.Windows.Automation.SelectionItemPattern]::Pattern).Select() } catch { "could not select the tab: $($_.Exception.Message)" }
    Start-Sleep -Milliseconds 600
    $btnCond = New-Object System.Windows.Automation.PropertyCondition($ae::ControlTypeProperty, $ct::Button)
    $buttons = @($t.FindAll($tree::Descendants, $btnCond))
    $buttons | ForEach-Object { "  button in tab: '" + $_.Current.Name + "' enabled=" + $_.Current.IsEnabled }
    $close = $buttons | Where-Object { $_.Current.Name -match '^Close' -and $_.Current.IsEnabled } | Select-Object -First 1
    if (-not $close) { "NOT closed: no enabled Close button in this tab"; continue }
    try {
        $close.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke()
        "pressed Close on: " + $t.Current.Name
    } catch { "NOT closed: " + $_.Exception.Message }
}
Start-Sleep -Seconds 1
"tabs left after: " + @(Find-CaptureTabs).Count
