import subprocess

ps = r"""
$k = @()
Get-CimInstance Win32_Process | Where-Object { ($_.CommandLine -match 'run_image\.ps1' -or $_.CommandLine -match 'frame-T8') -and $_.ProcessId -ne $PID } | ForEach-Object {
  $k += "$($_.ProcessId) $($_.Name)"
  try { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue } catch {}
}
"killed: " + ($k -join "; ")
Start-Sleep -Seconds 2
$lock = "$env:USERPROFILE\.banana\tab.lock"
if (Test-Path $lock) { "lock still held: " + (Get-Content $lock) } else { "no lock" }
"""
r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True)
print(r.stdout.strip()[-600:], r.stderr.strip()[:200])
