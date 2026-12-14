# r21: download TripoSR weights and config (MIT licence, read by helper r21-B on the model card and
# LICENSE) from Hugging Face into models\triposr\. Shows progress; writes logs\r21-triposr-download.log.
# Rule 23: searched C:, D:, E: at 17:13 to 17:16 for model.ckpt / TripoSR (logs\find-frame3d-20261212-171352.txt): not found.
$ErrorActionPreference = 'Continue'
$dst = 'E:\hare krishna\stratup\try-ON\models\triposr'
$log = 'E:\hare krishna\stratup\try-ON\logs\r21-triposr-download.log'
New-Item -ItemType Directory -Force $dst | Out-Null
$env:TEMP = 'E:\hare krishna\stratup\try-ON\work\frame3d-tmp'; $env:TMP = $env:TEMP
"start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log
foreach ($f in @('config.yaml', 'README.md', 'model.ckpt')) {
  $url = "https://huggingface.co/stabilityai/TripoSR/resolve/main/$f"
  "get $url" | Tee-Object -FilePath $log -Append
  & curl.exe -L --fail --retry 2 -o "$dst\$f" $url
  "exit $LASTEXITCODE  $f  $((Get-Item "$dst\$f" -ErrorAction SilentlyContinue).Length) bytes  $(Get-Date -Format 'HH:mm:ss')" | Tee-Object -FilePath $log -Append
}
"done $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Tee-Object -FilePath $log -Append
