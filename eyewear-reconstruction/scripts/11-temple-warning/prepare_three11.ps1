# Item 11 (copy of item 10's prepare_three.ps1, scratch path changed): same steps as item 8's prepare.ps1, but into work\11-tmp\three (item 10's own scratch).
# Copies three.js r160 + GLTFLoader (read-only source: try-ON\scripts\frame3d\web\) with Node-friendly imports.
$src = 'e:\hare krishna\stratup\try-ON\scripts\frame3d\web'
$tmp = 'e:\hare krishna\stratup\try-ON\eyewear-reconstruction\work\11-tmp\three'
New-Item -ItemType Directory -Force -Path $tmp | Out-Null
Copy-Item -LiteralPath "$src\vendor\three.module.min.js" -Destination $tmp
$enc = New-Object System.Text.UTF8Encoding($false)
$g = [IO.File]::ReadAllText("$src\vendor\GLTFLoader.js", $enc)
$g = $g.Replace("from 'three';", "from './three.module.min.js';").Replace("from '../utils/BufferGeometryUtils.js';", "from './BufferGeometryUtils.js';")
[IO.File]::WriteAllText("$tmp\GLTFLoader.js", $g, $enc)
$u = [IO.File]::ReadAllText("$src\utils\BufferGeometryUtils.js", $enc)
$u = $u.Replace("from 'three';", "from './three.module.min.js';")
[IO.File]::WriteAllText("$tmp\BufferGeometryUtils.js", $u, $enc)
Get-ChildItem $tmp | Select-Object Name, Length | Format-Table -AutoSize | Out-String
