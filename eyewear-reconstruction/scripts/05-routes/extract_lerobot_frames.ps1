# Item 5 (A6): take 3 frames (at 3 s, 10 s, 20 s) of the LeRobot front video into work\05-tmp\lerobot\
# with the ffmpeg already on this PC (rule 23; read only).
$root = "E:\hare krishna\stratup\try-ON\eyewear-reconstruction"
$ff = "C:\Users\Lenovo\Documents\windows-retail-app\builds\x64\release\src\ffmpeg.exe"
$vid = "$root\data\lerobot-manipulate-glasses\front_episode_000020.mp4"
$out = "$root\work\05-tmp\lerobot"
New-Item -ItemType Directory -Force $out | Out-Null
foreach ($t in 3, 10, 20) {
  & $ff -hide_banner -loglevel error -y -ss $t -i $vid -frames:v 1 "$out\lerobot_t$t.png"
}
Get-ChildItem $out | Select-Object Name, Length
