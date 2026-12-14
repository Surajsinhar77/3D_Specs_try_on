# Fetch a list of pages for r12b, one after another, with scripts/fetch_page.py.
# Usage: powershell -File r12b_fetch_list.ps1 LISTFILE
# LISTFILE: one page per line, "URL NAME" (space between). Lines starting with # are skipped.
param([string]$ListFile)
$fetch = "E:\hare krishna\stratup\try-ON\scripts\fetch_page.py"
foreach ($line in Get-Content -LiteralPath $ListFile) {
    if ($line.Trim() -eq "" -or $line.StartsWith("#")) { continue }
    $parts = $line.Split(" ")
    & C:\Python313\python.exe -I $fetch $parts[0] $parts[1] --chars 200
}
