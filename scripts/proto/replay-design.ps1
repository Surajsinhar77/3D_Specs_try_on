# r18: replay the design runs' hand tracks through the version 2 and version 3 rules in Node and
# count grabs, put-backs and false grabs (DESIGN tool; not judged). From the project folder:
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\proto\replay-design.ps1
$project = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
Set-Location $project
foreach ($src in 'D-pinch', 'D-turn', 'D-turnr', 'D-touch') {
    foreach ($v in @(@{ tag = 'v2'; opt = 'v3=0' }, @{ tag = 'v3'; opt = 'v3=1' })) {
        $out = "RP-$($v.tag)-$src"
        & 'C:\Program Files\nodejs\node.exe' scripts\proto\replay-gesture.mjs $src $out $v.opt | Select-Object -First 1
        $s = & 'C:\Python313\python.exe' scripts\proto\analyze_gesture_run.py $out 2>&1
        $j = Get-Content -Raw (Join-Path $project "results\proto\gesture-tryon\$out\summary.json") | ConvertFrom-Json
        $ev = ($j.events | ForEach-Object { if ($null -ne $_.grab_ok) { "e$($_.event):grab $($_.grab_ok) held $($_.held_share) back $($_.put_back_ok)" } else { "e$($_.event):grabs $($_.grabs)" } }) -join '; '
        "  $out : grabs ok $($j.grabs_ok), put back ok $($j.put_back_ok), false grabs $($j.false_grabs) | $ev"
    }
}
