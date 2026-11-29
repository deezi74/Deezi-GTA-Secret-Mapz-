# Serve Deezi GTA Secret Mapz locally on Windows. Usage: powershell -ExecutionPolicy Bypass -File scripts\serve.ps1 [-Port 8080]
param([int]$Port = 8080)
Set-Location (Join-Path $PSScriptRoot "..")
if (-not (Test-Path "data\index.json")) { Write-Host "data\index.json missing. Run: python tools\build.py"; exit 1 }
Write-Host "Deezi GTA Secret Mapz -> http://localhost:$Port  (Ctrl+C to stop)"
foreach ($py in @("py","python","python3")) {
  if (Get-Command $py -ErrorAction SilentlyContinue) { & $py -m http.server $Port --bind 127.0.0.1; exit $LASTEXITCODE }
}
if (Get-Command npx -ErrorAction SilentlyContinue) { npx --yes http-server -p $Port -a 127.0.0.1 -c-1 .; exit $LASTEXITCODE }
Write-Host "No web server found. Install Python with: winget install Python.Python.3.12"
exit 1
