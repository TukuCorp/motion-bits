import os
import subprocess
import time
from pathlib import Path

ps = r"""
$out = @()
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'banana\.py|music_chat|fetch_music|assemble\.py|wait_quota|quota_image|run_video|run_music' } | ForEach-Object { $out += "PROC $($_.ProcessId) $($_.Name) " + $_.CommandLine.Substring(0, [Math]::Min(120, $_.CommandLine.Length)) }
$lock = "$env:USERPROFILE\.banana\tab.lock"
if (Test-Path $lock) { $out += "LOCK " + (Get-Content $lock) } else { $out += "NO LOCK" }
schtasks /query /fo csv /nh 2>$null | Select-String -Pattern 'banana|quota|son-thuy|motion' | ForEach-Object { $out += "TASK " + $_.Line }
$out += "CHECKED " + (Get-Date -Format 'HH:mm:ss')
$out | Set-Content -Encoding ASCII "C:\Users\tukum\Downloads\motion-bits\productions\son-thuy\c-manhua\film\_scratch\quiet_check.txt"
"""
subprocess.run(["powershell", "-NoProfile", "-Command", ps], timeout=90)
p = Path(__file__).resolve().parent / "quiet_check.txt"
print(p.read_text(encoding="ascii", errors="replace"))
