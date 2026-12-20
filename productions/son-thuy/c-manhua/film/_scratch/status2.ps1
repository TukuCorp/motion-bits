$ErrorActionPreference = "SilentlyContinue"
$out = @()
$out += (Get-Date -Format "HH:mm:ss")
$lock = "$env:USERPROFILE\.banana\tab.lock"
if (Test-Path $lock) { $out += "LOCK " + (Get-Content $lock) + " at " + (Get-Item $lock).LastWriteTime.ToString("HH:mm:ss") } else { $out += "NO LOCK" }
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*fetch_music*' -or $_.CommandLine -like '*music_chat*' } | ForEach-Object { $out += "$($_.ProcessId) $($_.Name) " + $_.CommandLine.Substring(0, [Math]::Min(110, $_.CommandLine.Length)) }
Get-ChildItem "$PSScriptRoot\..\music" | ForEach-Object { $out += "$($_.Name) $($_.Length) $($_.LastWriteTime.ToString('HH:mm:ss'))" }
if (Test-Path "$PSScriptRoot\fetchB.log") { $out += "fetchB.log:"; (Get-Content "$PSScriptRoot\fetchB.log") | ForEach-Object { $out += $_.Substring(0, [Math]::Min(220, $_.Length)) } }
[System.IO.File]::WriteAllLines((Join-Path $PSScriptRoot "status.out.txt"), $out)
