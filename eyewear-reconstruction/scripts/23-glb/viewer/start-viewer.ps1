# Starts the local model viewer (2026-12-17). Serves the try-ON folder on http://127.0.0.1:8796 ONLY (this computer)
# with serve.py (Python standard library, correct file types; no install), and opens the viewer in Chrome; the viewer
# lists every built model (results/23-glb/models/index.json). Close this window to stop the server.
# Usage: powershell -ExecutionPolicy Bypass -File start-viewer.ps1
Start-Process "http://127.0.0.1:8796/eyewear-reconstruction/scripts/23-glb/viewer/index.html"
& "C:\Python313\python.exe" (Join-Path $PSScriptRoot "serve.py") 8796
