# r22: load and render the copy's GLB in three.js r160 (headless Chrome) to check it loads with its
# hand-set materials. Starts server_rf.js (port 8796), runs render_rf.js, stops the server.
$sc = "E:\hare krishna\stratup\try-ON\scripts\realframe"
$log = "E:\hare krishna\stratup\try-ON\logs\realframe-render-check.log"
"start $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -FilePath $log -Encoding utf8
$srv = Start-Process node -ArgumentList "`"$sc\server_rf.js`"", "8796" -PassThru -WindowStyle Minimized
Start-Sleep -Seconds 2
"server pid $($srv.Id)" | Out-File -FilePath $log -Encoding utf8 -Append
& node "$sc\render_rf.js" "$sc\render_jobs_v8.json" 2>&1 | ForEach-Object { "$_" } | Out-File -FilePath $log -Encoding utf8 -Append
"render exit $LASTEXITCODE" | Out-File -FilePath $log -Encoding utf8 -Append
Stop-Process -Id $srv.Id -ErrorAction SilentlyContinue
"server stopped; end $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -FilePath $log -Encoding utf8 -Append
