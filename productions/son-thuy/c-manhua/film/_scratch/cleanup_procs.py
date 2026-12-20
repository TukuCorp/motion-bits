import subprocess

ps = r"""
$ids = @()
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'audit_tests\.py|wait_and_check\.ps1|wait_assemble\.ps1|verify_final\.py' } | ForEach-Object {
  if ($_.ProcessId -ne $PID) { $ids += $_.ProcessId }
}
foreach ($id in $ids) { try { Stop-Process -Id $id -Force -ErrorAction SilentlyContinue } catch {} }
"killed: " + ($ids -join ",")
Start-Sleep -Seconds 2
(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'audit_tests\.py|wait_and_check\.ps1|assemble\.py|music_chat|banana\.py' -and $_.ProcessId -ne $PID } | Measure-Object).Count
"""
r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True)
print(r.stdout.strip()[-300:], r.stderr.strip()[:200])
