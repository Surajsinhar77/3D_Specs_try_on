# r21: download the TripoSR source code (MIT, VAST-AI-Research/TripoSR, branch main) file by file
# from raw.githubusercontent.com into work\downloads\triposr-code\ (github.com itself sometimes does not
# resolve on this PC). Log: logs\r21-triposr-code.log
$dst = 'E:\hare krishna\stratup\try-ON\work\downloads\triposr-code'
$log = 'E:\hare krishna\stratup\try-ON\logs\r21-triposr-code.log'
$base = 'https://raw.githubusercontent.com/VAST-AI-Research/TripoSR/main'
$files = @('LICENSE', 'requirements.txt', 'run.py', 'tsr/system.py', 'tsr/utils.py', 'tsr/bake_texture.py',
  'tsr/models/isosurface.py', 'tsr/models/nerf_renderer.py', 'tsr/models/network_utils.py',
  'tsr/models/tokenizers/image.py', 'tsr/models/tokenizers/triplane.py',
  'tsr/models/transformer/attention.py', 'tsr/models/transformer/basic_transformer_block.py',
  'tsr/models/transformer/transformer_1d.py')
"start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -Encoding utf8 $log
foreach ($f in $files) {
  $out = Join-Path $dst ($f -replace '/', '\')
  New-Item -ItemType Directory -Force (Split-Path $out) | Out-Null
  & curl.exe -s -m 60 --fail -o $out "$base/$f"
  "$LASTEXITCODE $((Get-Item $out -ErrorAction SilentlyContinue).Length) $f" | Out-File -Encoding utf8 -Append $log
}
"done $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -Encoding utf8 -Append $log
