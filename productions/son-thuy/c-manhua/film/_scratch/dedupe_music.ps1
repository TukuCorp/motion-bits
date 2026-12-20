$m = Join-Path $PSScriptRoot "..\music"
Remove-Item (Join-Path $m "scoreA-2.wav"), (Join-Path $m "scoreA-3.wav") -ErrorAction SilentlyContinue
if (Test-Path (Join-Path $m "scoreA-1.wav")) { Rename-Item (Join-Path $m "scoreA-1.wav") "candA-Mountain-Flood.wav" -ErrorAction SilentlyContinue }
Get-ChildItem $m | ForEach-Object { "$($_.Name) $($_.Length)" }
