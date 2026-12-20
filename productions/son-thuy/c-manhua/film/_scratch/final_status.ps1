$ErrorActionPreference = "SilentlyContinue"
$out = @()
$out += (Get-Date -Format "HH:mm:ss")
$lock = "$env:USERPROFILE\.banana\tab.lock"
if (Test-Path $lock) { $out += "LOCK " + (Get-Content $lock) } else { $out += "NO LOCK" }
$mine = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*film/_scratch*' -or $_.CommandLine -like '*film\_scratch*' -or $_.CommandLine -like '*assemble.py*' -or $_.CommandLine -like '*music_chat*' -or $_.CommandLine -like '*fetch_music*' -or $_.CommandLine -like '*run_image*' -or $_.CommandLine -like '*wait_quota*' }
foreach ($p in $mine) { if ($p.CommandLine -notlike '*status*.ps1' -and $p.CommandLine -notlike '*Get-CimInstance*') { $out += "PROC $($p.ProcessId) $($p.Name) " + $p.CommandLine.Substring(0, [Math]::Min(100, $p.CommandLine.Length)) } }
$out += "files in film:"
Get-ChildItem "C:\Users\tukum\Downloads\motion-bits\productions\son-thuy\c-manhua\film" -File | ForEach-Object { $out += "  $($_.Name) $($_.Length)" }
[System.IO.File]::WriteAllLines("C:\Users\tukum\Downloads\motion-bits\productions\son-thuy\c-manhua\film\_scratch\final_status.txt", $out)
