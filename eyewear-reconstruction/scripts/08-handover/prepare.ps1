# Copies the project's three.js r160 and GLTFLoader (read only source: try-ON/scripts/frame3d/web/) into
# eyewear-reconstruction/work/08-tmp/ with the two imports pointed at local files, so Node can run them.
$src = 'e:\hare krishna\stratup\try-ON\scripts\frame3d\web'
$tmp = 'e:\hare krishna\stratup\try-ON\eyewear-reconstruction\work\08-tmp'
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
