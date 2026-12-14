# Checker v2: run recompute_controls.py on each product folder of r6 and print the key
# numbers of every A-* run in one line each. Read only.
$py = "C:\Python313\python.exe"
$sc = "E:\hare krishna\stratup\try-ON\scripts\checker\recompute_controls.py"
$base = "E:\hare krishna\stratup\try-ON\results\rig\measure"
foreach ($prod in "auglio", "shopar", "jeeliz", "warbyparker", "trylive", "webarrocks", "virtualtry") {
    if (-not (Test-Path (Join-Path $base $prod))) { "$prod : no folder"; continue }
    & $py $sc $base $prod 2>&1 | Where-Object { $_ -match '^A-' } | ForEach-Object {
        $o = $_
        $g = { param($k) [regex]::Match($o, '"' + $k + '": ([^,}]+)').Groups[1].Value }
        "{0}/{1}: glasses {2} delay {3} fps {4} k_noshake {5} prod_read {6}" -f $prod, $o.Split(' ')[0], (& $g 'first_glasses_t'), (& $g 'picture_delay_mean'), (& $g 'rate_from_median_interval'), (& $g 'lag_fit_k_no_shake'), (& $g 'prod_read_share')
    }
}
