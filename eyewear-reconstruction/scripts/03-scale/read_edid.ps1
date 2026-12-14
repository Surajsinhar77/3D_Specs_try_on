# Reads every display's EDID from the registry (read only) and prints: maker code, product code,
# panel name text, image size in mm from the detailed timing descriptor, and the native resolution.
# Used by item 3 to know whether this laptop's screen pixel size can be known exactly.
$base = 'HKLM:\SYSTEM\CurrentControlSet\Enum\DISPLAY'
Get-ChildItem $base -ErrorAction SilentlyContinue | ForEach-Object {
    Get-ChildItem $_.PSPath -ErrorAction SilentlyContinue | ForEach-Object {
        $p = Join-Path $_.PSPath 'Device Parameters'
        $e = (Get-ItemProperty -Path $p -Name EDID -ErrorAction SilentlyContinue).EDID
        if ($e -and $e.Length -ge 128) {
            $m = ($e[8] * 256) + $e[9]
            $maker = [string][char](64 + (($m -shr 10) -band 31)) + [char](64 + (($m -shr 5) -band 31)) + [char](64 + ($m -band 31))
            $prod = '{0:X4}' -f ($e[10] + 256 * $e[11])
            $d = 54   # first detailed timing descriptor
            $hpix = $e[$d + 2] + 256 * (($e[$d + 4] -shr 4) -band 15)
            $vpix = $e[$d + 5] + 256 * (($e[$d + 7] -shr 4) -band 15)
            $hmm  = $e[$d + 12] + 256 * (($e[$d + 14] -shr 4) -band 15)
            $vmm  = $e[$d + 13] + 256 * ($e[$d + 14] -band 15)
            $texts = @()
            foreach ($k in 72, 90, 108) {
                if ($e[$k] -eq 0 -and $e[$k + 1] -eq 0 -and ($e[$k + 3] -eq 0xFE -or $e[$k + 3] -eq 0xFC)) {
                    $texts += (-join ($e[($k + 5)..($k + 17)] | ForEach-Object { [char]$_ })).Trim()
                }
            }
            "{0}  maker {1}  product {2}  texts [{3}]  DTD {4}x{5} px  image {6} x {7} mm  cm-bytes {8} x {9}" -f $_.PSChildName, $maker, $prod, ($texts -join ' | '), $hpix, $vpix, $hmm, $vmm, $e[21], $e[22]
        }
    }
}
