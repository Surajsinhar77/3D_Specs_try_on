# Checker v9: check r21's clean-up claims (section C) against the disk. Read only.
$p = 'E:\hare krishna\stratup\try-ON'
function Get-SizeMB($path) {
  if (-not (Test-Path -LiteralPath $path)) { return 'ABSENT' }
  $s = (Get-ChildItem -LiteralPath $path -Recurse -File -Force -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum
  if ($null -eq $s) { $s = 0 }
  return [math]::Round($s / 1MB, 2)
}
"== paths that section C says were deleted"
foreach ($x in @('models\triposr\model.ckpt', 'work\pylib', 'work\frame3d-tmp', 'work\pip-cache', 'work\chrome-rig\frame3d',
                 'work\downloads\triposr-code', 'work\hf-cache', 'results\frame3d\renders_degraded')) {
  "{0}: {1}" -f $x, (Get-SizeMB "$p\$x")
}
"== models\triposr"
Get-ChildItem -LiteralPath "$p\models\triposr" -Force -ErrorAction SilentlyContinue | Select-Object Name, Length | Format-Table -AutoSize | Out-String
"== ring / ring_backlit folders left in renders"
Get-ChildItem -LiteralPath "$p\results\frame3d\renders" -Directory | ForEach-Object {
  $id = $_.Name
  $sub = (Get-ChildItem -LiteralPath $_.FullName -Directory | Select-Object -ExpandProperty Name) -join ','
  "{0}: {1}" -f $id, $sub
}
"== tuning GLB files left"
(Get-ChildItem -LiteralPath "$p\results\frame3d" -Recurse -Filter *.glb | Where-Object { $_.FullName -match '\\tun' }).Count
"== GLB files left in results\frame3d by folder"
Get-ChildItem -LiteralPath "$p\results\frame3d" -Recurse -Filter *.glb | Group-Object { ($_.FullName.Replace("$p\results\frame3d\", '') -split '\\')[0] } |
  Select-Object Name, Count, @{n = 'MB'; e = { [math]::Round(($_.Group | Measure-Object Length -Sum).Sum / 1MB, 1) } } | Format-Table -AutoSize | Out-String
"== sizes (MB)"
foreach ($x in @('results\frame3d', 'results\frame3d\m1', 'results\frame3d\m2', 'results\frame3d\m2b', 'results\frame3d\m4', 'results\frame3d\m5',
                 'results\frame3d\m3', 'results\frame3d\sheets', 'results\frame3d\gt', 'results\frame3d\renders', 'results\frame3d\eval',
                 'results\frame3d\floor', 'work\downloads\sunglasses-khronos', 'scripts\frame3d', 'models\triposr')) {
  "{0}: {1}" -f $x, (Get-SizeMB "$p\$x")
}
"r21 logs: " + ((Get-ChildItem "$p\logs" -Filter 'r21-*').Count) + " files, " + [math]::Round(((Get-ChildItem "$p\logs" -Filter 'r21-*' | Measure-Object Length -Sum).Sum / 1MB), 3) + " MB"
"== free disk"
Get-PSDrive C, D, E | ForEach-Object { "{0}: {1:N3} GB free" -f $_.Name, ($_.Free / 1GB) }
"== processes"
Get-CimInstance Win32_Process -Filter "Name='python.exe' OR Name='node.exe' OR Name='chrome.exe'" | Select-Object ProcessId, Name, @{n = 'cmd'; e = { if ($_.CommandLine) { $_.CommandLine.Substring(0, [math]::Min(140, $_.CommandLine.Length)) } } } | Format-Table -AutoSize | Out-String -Width 220
Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -match 'frame3d|r21|run_chain' } | Select-Object ProcessId, @{n = 'cmd'; e = { $_.CommandLine.Substring(0, [math]::Min(160, $_.CommandLine.Length)) } } | Format-Table -AutoSize | Out-String -Width 220
"== C: Hugging Face cache"
Test-Path 'C:\Users\Lenovo\.cache\huggingface'
