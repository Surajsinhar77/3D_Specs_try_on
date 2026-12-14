# Calls Lens Studio's own local control server (MCP, http://localhost:50040/mcp).
# The server's access token is taken in memory only: the script presses "Copy MCP Config"
# in Lens Studio's open "MCP Server" dialog (AI Assistant > AI Model Context Protocol >
# Configure Server), reads the clipboard, then puts the clipboard's earlier text back.
# The token is never printed and never written to a file.
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File mcp-call.ps1 list
#   powershell -NoProfile -ExecutionPolicy Bypass -File mcp-call.ps1 call TOOL_NAME ARGS_JSON_FILE [MAX_CHARS]
#   powershell -NoProfile -ExecutionPolicy Bypass -File mcp-call.ps1 schema TOOL_NAME
# Every call is logged (tool name and result size, not the token) in logs\r7-mcp.log.
param([Parameter(Mandatory = $true)][string]$Action, [string]$Tool = '', [string]$ArgsFile = '', [int]$MaxChars = 4000)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
$log = "E:\hare krishna\stratup\try-ON\logs\r7-mcp.log"
function Write-Log([string]$t) { $l = (Get-Date -Format "yyyy-MM-dd HH:mm:ss") + " " + $t; Add-Content -Encoding utf8 -Path $log -Value $l }
function Hide-Secret([string]$s, [string]$secret) { if ($secret) { return $s.Replace($secret, '(token)') } else { return $s } }

# 1. Token from the dialog, in memory.
$proc = Get-Process -Name "Lens Studio" | Select-Object -First 1
$condP = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ProcessIdProperty, $proc.Id)
$top = [System.Windows.Automation.AutomationElement]::RootElement.FindFirst([System.Windows.Automation.TreeScope]::Children, $condP)
$condB = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::NameProperty, 'Copy MCP Config')
$btn = $top.FindFirst([System.Windows.Automation.TreeScope]::Subtree, $condB)
if (-not $btn) { throw "the 'MCP Server' dialog is not open (no 'Copy MCP Config' button)" }
$before = $null
if ([System.Windows.Forms.Clipboard]::ContainsText()) { $before = [System.Windows.Forms.Clipboard]::GetText() }
$pat = $btn.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern)
$pat.Invoke()
$config = ''
for ($i = 0; $i -lt 15; $i++) {
  Start-Sleep -Milliseconds 300
  try { $config = [System.Windows.Forms.Clipboard]::GetText() } catch { $config = '' }
  if ($config -match 'mcp') { break }
}
if ($before -ne $null) { [System.Windows.Forms.Clipboard]::SetText($before) } else { [System.Windows.Forms.Clipboard]::Clear() }
$m = [regex]::Match($config, 'Bearer\s+([A-Za-z0-9_\-\.=+/]+)')
if (-not $m.Success) { throw "no bearer token found in the copied config (config has $($config.Length) chars)" }
$token = $m.Groups[1].Value
$url = 'http://localhost:50040/mcp'
$um = [regex]::Match($config, 'http://localhost:\d+/mcp')
if ($um.Success) { $url = $um.Value }

# 2. One MCP session: initialize, initialized, then the request.
$headers = @{ 'Authorization' = "Bearer $token"; 'Accept' = 'application/json, text/event-stream' }
function Send-Rpc($body, $sessionId) {
  $h = $headers.Clone()
  if ($sessionId) { $h['Mcp-Session-Id'] = $sessionId }
  $json = $body | ConvertTo-Json -Depth 30 -Compress
  $r = Invoke-WebRequest -Uri $url -Method Post -Headers $h -ContentType 'application/json' -Body ([System.Text.Encoding]::UTF8.GetBytes($json)) -UseBasicParsing -TimeoutSec 180
  $text = [System.Text.Encoding]::UTF8.GetString($r.RawContentStream.ToArray())
  # Streamable HTTP may answer as server-sent events: keep the last "data:" line.
  if ($text -match '(?m)^data:') { $text = ([regex]::Matches($text, '(?m)^data:\s?(.*)$') | Select-Object -Last 1).Groups[1].Value }
  return @{ text = $text; session = $r.Headers['Mcp-Session-Id'] }
}
$init = Send-Rpc @{ jsonrpc = '2.0'; id = 1; method = 'initialize'; params = @{ protocolVersion = '2025-03-26'; capabilities = @{}; clientInfo = @{ name = 'r7-research'; version = '0.1' } } } $null
$sid = $init.session
[void](Send-Rpc @{ jsonrpc = '2.0'; method = 'notifications/initialized' } $sid)
switch ($Action) {
  'list' {
    $res = Send-Rpc @{ jsonrpc = '2.0'; id = 2; method = 'tools/list' } $sid
    $obj = $res.text | ConvertFrom-Json
    if (-not $obj.result.tools) { $raw = Hide-Secret $res.text $token; Write-Host ("no tools; answer: " + $raw.Substring(0, [Math]::Min(600, $raw.Length))) }
    foreach ($t in $obj.result.tools) { $d = [string]$t.description; if ($d.Length -gt 140) { $d = $d.Substring(0, 140) + '...' }; Write-Host ("{0}: {1}" -f $t.name, $d) }
    Write-Log ("list: {0} tools" -f $obj.result.tools.Count)
  }
  'schema' {
    $res = Send-Rpc @{ jsonrpc = '2.0'; id = 2; method = 'tools/list' } $sid
    $obj = $res.text | ConvertFrom-Json
    $t = $obj.result.tools | Where-Object { $_.name -eq $Tool }
    Write-Host ($t | ConvertTo-Json -Depth 30)
  }
  'call' {
    $arguments = @{}
    if ($ArgsFile) { $arguments = Get-Content -Raw -Encoding utf8 $ArgsFile | ConvertFrom-Json }
    $res = Send-Rpc @{ jsonrpc = '2.0'; id = 2; method = 'tools/call'; params = @{ name = $Tool; arguments = $arguments } } $sid
    $out = Hide-Secret $res.text $token
    Write-Log ("call {0} ({1}): {2} chars back" -f $Tool, $ArgsFile, $out.Length)
    if ($out.Length -gt $MaxChars) { $out = $out.Substring(0, $MaxChars) + " ...(" + $out.Length + " chars)" }
    Write-Host $out
  }
  default { throw "unknown action $Action" }
}
