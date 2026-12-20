$ErrorActionPreference = "SilentlyContinue"
$out = @()
$out += (Get-Date -Format "HH:mm:ss")
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*assemble.py*' -or $_.CommandLine -like '*ffmpeg*' -or $_.CommandLine -like '*music_chat*' -or $_.CommandLine -like '*fetch_music*' } | ForEach-Object { $out += "$($_.ProcessId) $($_.Name) " + $_.CommandLine.Substring(0, [Math]::Min(140, $_.CommandLine.Length)) }
$f = "C:\Users\tukum\Downloads\motion-bits\productions\son-thuy\c-manhua\film\assemble.py"
$out += "assemble.py lines: " + (Get-Content $f).Count
$out += "scratch files:"
Get-ChildItem "C:\Users\tukum\Downloads\motion-bits\productions\son-thuy\c-manhua\film\_scratch" | Where-Object { $_.Name -like 'pilot_test*' -or $_.Name -like 't1_test*' -or $_.Name -like '*.log' } | ForEach-Object { $out += "  $($_.Name) $($_.Length) $($_.LastWriteTime.ToString('HH:mm:ss'))" }
[System.IO.File]::WriteAllLines("C:\Users\tukum\Downloads\motion-bits\productions\son-thuy\c-manhua\film\_scratch\status.out.txt", $out)
