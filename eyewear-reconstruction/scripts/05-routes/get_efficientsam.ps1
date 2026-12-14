# Item 5 (A6): download EfficientSAM-Ti ONNX (Apache-2.0) into eyewear-reconstruction\models\efficientsam
# after the rule-23 search found no SAM-family file on this PC (logs\05-find-seg-*.txt).
$root = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction"
$dst = Join-Path $root "models\efficientsam"
New-Item -ItemType Directory -Force $dst | Out-Null
$log = Join-Path $root "logs\05-get-efficientsam.log"
"start $(Get-Date -Format 'HH:mm:ss')" | Out-File $log -Encoding utf8
$ProgressPreference = 'SilentlyContinue'
$files = @(
  @("https://huggingface.co/yunyangx/EfficientSAM/resolve/main/efficientsam_ti_encoder.onnx", "efficientsam_ti_encoder.onnx"),
  @("https://huggingface.co/yunyangx/EfficientSAM/resolve/main/efficientsam_ti_decoder.onnx", "efficientsam_ti_decoder.onnx"),
  @("https://raw.githubusercontent.com/yformer/EfficientSAM/main/LICENSE", "LICENSE.txt")
)
foreach ($f in $files) {
  $out = Join-Path $dst $f[1]
  $t0 = Get-Date
  try {
    Invoke-WebRequest -Uri $f[0] -OutFile $out -UseBasicParsing
    $h = (Get-FileHash $out -Algorithm SHA256).Hash
    $len = (Get-Item $out).Length
    "$($f[0])`t$(Get-Date -Format 'HH:mm:ss')`t$len bytes`tSHA256 $h`t$([int]((Get-Date)-$t0).TotalSeconds) s" | Out-File $log -Append -Encoding utf8
  } catch {
    "FAILED $($f[0]) : $($_.Exception.Message)" | Out-File $log -Append -Encoding utf8
  }
}
"end $(Get-Date -Format 'HH:mm:ss')" | Out-File $log -Append -Encoding utf8
