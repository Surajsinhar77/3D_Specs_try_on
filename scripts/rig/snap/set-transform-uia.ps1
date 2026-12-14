# Sets the selected object's Transform in Lens Studio's Inspector through UI Automation
# (the number boxes are Qt spin boxes; index 0-2 position, 3-5 rotation, 6-8 scale, in
# the order UI Automation lists them). Prints each box's value after setting.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File set-transform-uia.ps1 "INDEX=VALUE" ["INDEX=VALUE" ...]
$uia = Join-Path $PSScriptRoot 'uia.ps1'
foreach ($pair in $args) {
  $i, $v = $pair.Split('=')
  & powershell -NoProfile -ExecutionPolicy Bypass -File $uia range "Lens Studio" "class:Es::Ui::DoubleSpinBox" $v $i | Select-Object -Last 1
}
