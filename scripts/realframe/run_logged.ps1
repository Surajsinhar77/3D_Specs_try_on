# r22: run one Python step with its output and start / end times in logs\realframe-<Name>.log
# Usage: run_logged.ps1 -Name NAME -Script SCRIPT.py [ARGS ...]
param([Parameter(Mandatory = $true)][string]$Name, [Parameter(Mandatory = $true)][string]$Script,
      [Parameter(ValueFromRemainingArguments = $true)][string[]]$Rest)
$env:TEMP = "E:\hare krishna\stratup\try-ON\work\realframe-tmp"; $env:TMP = $env:TEMP
$log = "E:\hare krishna\stratup\try-ON\logs\realframe-$Name.log"
$os = Get-CimInstance Win32_OperatingSystem
$commit = ($os.TotalVirtualMemorySize - $os.FreeVirtualMemory) / 1MB
$limit = $os.TotalVirtualMemorySize / 1MB
$cfree = (Get-PSDrive C).Free / 1GB
"start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  committed {0:N2} of {1:N2} GB, C: free {2:N2} GB" -f $commit, $limit, $cfree | Out-File -FilePath $log -Encoding utf8
"command: python $Script $($Rest -join ' ')" | Out-File -FilePath $log -Encoding utf8 -Append
& C:\Python313\python.exe $Script @Rest 2>&1 | ForEach-Object { "$_" } | Out-File -FilePath $log -Encoding utf8 -Append
"exit code $LASTEXITCODE" | Out-File -FilePath $log -Encoding utf8 -Append
"end $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -FilePath $log -Encoding utf8 -Append
