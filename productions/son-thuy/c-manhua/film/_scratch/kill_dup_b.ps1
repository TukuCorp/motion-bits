$ErrorActionPreference = "SilentlyContinue"
# kill only the duplicate music_chat process launched with the candB prefix (PID 11768) and its wrapper shell 5808
$procs = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*music_chat.py*' -and $_.CommandLine -like '*candB*' }
foreach ($p in $procs) { "kill $($p.ProcessId) $($p.Name)"; Stop-Process -Id $p.ProcessId -Force }
Stop-Process -Id 5808 -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*music_chat*' } | ForEach-Object { "still: $($_.ProcessId) " + $_.CommandLine.Substring(0, [Math]::Min(120, $_.CommandLine.Length)) }
