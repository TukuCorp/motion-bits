$ErrorActionPreference = "SilentlyContinue"
for ($i = 0; $i -lt 60; $i++) {
  $ps = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*assemble.py*' }
  if (-not $ps) { break }
  Start-Sleep -Seconds 3
}
$out = @()
$out += (Get-Date -Format "HH:mm:ss")
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*assemble.py*' } | ForEach-Object { $out += "RUNNING $($_.ProcessId)" }
$out += "t1_test files:"
Get-ChildItem "C:\Users\tukum\Downloads\motion-bits\productions\son-thuy\c-manhua\film\_scratch\t1_test*" | ForEach-Object { $out += "  $($_.Name) $($_.Length) $($_.LastWriteTime.ToString('HH:mm:ss'))" }
$out += "log:"
Get-Content "C:\Users\tukum\Downloads\motion-bits\productions\son-thuy\c-manhua\film\_scratch\t1_test.log" | ForEach-Object { $out += $_ }
[System.IO.File]::WriteAllLines("C:\Users\tukum\Downloads\motion-bits\productions\son-thuy\c-manhua\film\_scratch\status.out.txt", $out)
