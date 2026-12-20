$ErrorActionPreference = "SilentlyContinue"
Set-Location "C:\Users\tukum\Downloads\motion-bits\productions\son-thuy\c-manhua"
for ($i = 0; $i -lt 100; $i++) {
  $ps = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*assemble.py*' }
  if (-not $ps -and $i -gt 4) { break }
  Start-Sleep -Seconds 3
}
python -X utf8 film/_scratch/verify_final.py
python -X utf8 film/_scratch/clean_txt.py
python -X utf8 -c "import pathlib; p=pathlib.Path('film/_scratch/final_checks.ascii.txt'); pathlib.Path('film/_scratch/vc_out.txt').write_text(p.read_text(encoding='ascii') if p.exists() else 'no file', encoding='ascii')"
