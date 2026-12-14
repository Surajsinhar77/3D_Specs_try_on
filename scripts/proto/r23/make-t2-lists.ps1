# r23 (2026-12-13): write the test 2 lists (smoke and judged) for the way chosen from test 1 by the
# rule of section 1.4 of the write-up, and for A1 (mode A with the SAME options, so the two ways get
# the same files and settings; only "prepared before the click or not" differs). Both with frame=1.
# Usage: powershell -NoProfile -File scripts\proto\r23\make-t2-lists.ps1 -Name c2 -Mode W -Extra "fdel=CPU;nohand=1;catchup=1;pipe=1" [-AExtra "..."]
# -AExtra: the options for A1 when they must differ in form only (for example trackworker=1, which
#  the runner adds by itself for mode W but not for mode A).
param([Parameter(Mandatory = $true)][string]$Name, [Parameter(Mandatory = $true)][string]$Mode,
      [Parameter(Mandatory = $true)][string]$Extra, [string]$AExtra = '')
$L = Join-Path (Split-Path -Parent $PSScriptRoot) 'r23\lists'
if (-not $AExtra) { $AExtra = $Extra }
$best = "page=r23 mode=$Mode clickFrom=nav approach=1 extra=$Extra;frame=1"
$a1 = "page=r23 mode=A clickFrom=nav approach=1 extra=$AExtra;frame=1"
$smoke = @("# r23 test 2 SMOKE list (driver checks, NOT judged): compression, throttling, the frame file, worker downloads.",
  "run=S2-$Name-fast4g-5 net=fast4g clickAtMs=5000 shot=1 $best",
  "run=S2-A1-fast4g-5 net=fast4g clickAtMs=5000 shot=1 $a1")
Set-Content -LiteralPath (Join-Path $L 't2-smoke.txt') -Value $smoke -Encoding UTF8
$lines = @("# r23 test 2 JUDGED list (limits N1 to N4 in section 1.5 of the write-up, written 01:58). Way '$Name' (chosen",
  "# from test 1 by the rule of 1.4) and A1 (mode A, same options). Click 5, 15, 30 s after the page was opened;",
  "# Chrome's Slow 4G and Fast 4G presets; 3 rounds, the 12 configurations take turns in each round.")
foreach ($r in 1..3) {
  foreach ($net in 'slow4g', 'fast4g') {
    foreach ($ck in 5, 15, 30) {
      $lines += "run=T2-$Name-$net-$ck-$r net=$net clickAtMs=$($ck * 1000) $best"
      $lines += "run=T2-A1-$net-$ck-$r net=$net clickAtMs=$($ck * 1000) $a1"
    }
  }
}
Set-Content -LiteralPath (Join-Path $L 't2-judged.txt') -Value $lines -Encoding UTF8
Get-Content -LiteralPath (Join-Path $L 't2-smoke.txt')
"judged lines: $(($lines | Where-Object { $_ -like 'run=*' }).Count)"
