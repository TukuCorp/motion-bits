$ErrorActionPreference = "SilentlyContinue"
# keep the lock holder (25548 line = first sender), kill the duplicate launcher (5808 wrapper + 11768 python)
foreach ($id in 11768, 5808) {
  $p = Get-CimInstance Win32_Process -Filter "ProcessId=$id"
  if ($p) { "killing $id $($p.Name)"; Stop-Process -Id $id -Force }
}
Start-Sleep -Seconds 2
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*music_chat*' } | ForEach-Object { "$($_.ProcessId) $($_.Name) " + $_.CommandLine.Substring(0, [Math]::Min(130, $_.CommandLine.Length)) }
$lock = "$env:USERPROFILE\.banana\tab.lock"
if (Test-Path $lock) { "LOCK " + (Get-Content $lock) } else { "NO LOCK" }
