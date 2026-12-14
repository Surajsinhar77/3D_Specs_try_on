# Replaces the placeholder {{T}} with the clock time read in this same run, so no time is ever typed
# by hand (memory/mistakes-made-in-the-first-discussion.md, mistakes 26 and 31).
# Usage: & "...\scripts\stamp_time.ps1" -Files "<file1>","<file2>"
# Writes UTF-8 without a byte-order mark and keeps each file's line endings.
param([string[]]$Files)
$t = Get-Date -Format 'HH:mm:ss'
$enc = New-Object System.Text.UTF8Encoding($false)
foreach ($f in $Files) {
    $text = [System.IO.File]::ReadAllText($f, $enc)
    $n = ([regex]::Matches($text, '\{\{T\}\}')).Count
    if ($n -gt 0) { [System.IO.File]::WriteAllText($f, $text.Replace('{{T}}', $t), $enc) }
    "$f : $n placeholder(s) set to $t"
}
