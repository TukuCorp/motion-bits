$ErrorActionPreference = "SilentlyContinue"
$out = @()
$out += (Get-Date -Format "HH:mm:ss")
$lock = "$env:USERPROFILE\.banana\tab.lock"
if (Test-Path $lock) { $out += "LOCK " + (Get-Content $lock) + " at " + (Get-Item $lock).LastWriteTime.ToString("HH:mm:ss") } else { $out += "NO LOCK" }
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*run_image*' -or $_.CommandLine -like '*frame-T8*' -or $_.CommandLine -like '*banana.py*' } | ForEach-Object { $out += "$($_.ProcessId) $($_.Name) " + $_.CommandLine.Substring(0, [Math]::Min(150, $_.CommandLine.Length)) }
$out += "frames:"
Get-ChildItem "C:\Users\tukum\Downloads\motion-bits\productions\son-thuy\c-manhua\film\frames" | ForEach-Object { $out += "  $($_.Name) $($_.Length) $($_.LastWriteTime.ToString('HH:mm:ss'))" }
$out | Set-Content -Encoding ASCII "C:\Users\tukum\Downloads\motion-bits\productions\son-thuy\c-manhua\film\_scratch\st.txt"
