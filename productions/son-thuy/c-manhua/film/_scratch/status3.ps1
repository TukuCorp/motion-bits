$ErrorActionPreference = "SilentlyContinue"
Get-Date -Format "HH:mm:ss"
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*assemble.py*' -or $_.CommandLine -like '*ffmpeg*' } | ForEach-Object { "$($_.ProcessId) $($_.Name) " + $_.CommandLine.Substring(0, [Math]::Min(140, $_.CommandLine.Length)) }
Get-ChildItem "$PSScriptRoot\..\_scratch" | Where-Object { $_.Name -match 'test|work' } | ForEach-Object { "$($_.Name) $($_.Length) $($_.LastWriteTime.ToString('HH:mm:ss'))" }
if (Test-Path "$PSScriptRoot\work\video_only.mp4") { "work video_only: " + (Get-Item "$PSScriptRoot\work\video_only.mp4").Length + " " + (Get-Item "$PSScriptRoot\work\video_only.mp4").LastWriteTime.ToString('HH:mm:ss') }
