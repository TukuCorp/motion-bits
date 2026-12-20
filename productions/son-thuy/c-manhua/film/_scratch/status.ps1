$ErrorActionPreference = "SilentlyContinue"
Get-Date -Format "HH:mm:ss"
$lock = "$env:USERPROFILE\.banana\tab.lock"
if (Test-Path $lock) { "LOCK " + (Get-Content $lock) + " at " + (Get-Item $lock).LastWriteTime.ToString("HH:mm:ss") } else { "NO LOCK" }
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*fetch_music*' -or $_.CommandLine -like '*music_chat*' -or $_.CommandLine -like '*banana.py*' } | ForEach-Object { "$($_.ProcessId) $($_.Name) " + $_.CommandLine.Substring(0, [Math]::Min(110, $_.CommandLine.Length)) }
Get-ChildItem "$PSScriptRoot\..\music" | ForEach-Object { "$($_.Name) $($_.Length) $($_.LastWriteTime.ToString('HH:mm:ss'))" }
if (Test-Path "$PSScriptRoot\fetch_probe.log") { "probe log lines: " + (Get-Content "$PSScriptRoot\fetch_probe.log").Count; Get-Content "$PSScriptRoot\fetch_probe.log" | Select-Object -First 3 | ForEach-Object { $_.Substring(0, [Math]::Min(260, $_.Length)) } }
