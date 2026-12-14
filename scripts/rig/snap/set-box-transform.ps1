# Sets the selected Box's Position and Scale in Lens Studio's Inspector, by clicking each
# number field and typing (post-input.ps1 settext). Field positions were read from
# results\rig\snap\ls\10_box.png (window at 0,0, 150 % scale).
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File set-box-transform.ps1 PX PY PZ SX SY SZ
param([string]$PX = '0', [string]$PY = '2.5', [string]$PZ = '9', [string]$SX = '14', [string]$SY = '4', [string]$SZ = '0.5')
$post = Join-Path $PSScriptRoot 'post-input.ps1'
$fields = @(
  @{ x = 1056; y = 282; v = $PX }, @{ x = 1150; y = 282; v = $PY }, @{ x = 1226; y = 282; v = $PZ },
  @{ x = 1056; y = 354; v = $SX }, @{ x = 1150; y = 354; v = $SY }, @{ x = 1226; y = 354; v = $SZ })
foreach ($f in $fields) {
  $env:R7_TEXT = $f.v
  & powershell -NoProfile -ExecutionPolicy Bypass -File $post -Action settext -ProcessName "Lens Studio" -WindowName main -X $f.x -Y $f.y
}
