$ErrorActionPreference = "Continue"
Set-Location (Join-Path $PSScriptRoot "..\..")
python -X utf8 film/assemble.py --cuts c01,c02 --out film/_scratch/t1_test.mp4 *> film/_scratch/t1_test.log
"exit=$LASTEXITCODE" | Out-File -Append film/_scratch/t1_test.log
python -X utf8 -c "import sys; sys.path.insert(0,'film'); import assemble as A; from pathlib import Path; A.make_strip(Path('film/_scratch/t1_test.mp4'), Path('film/_scratch/t1_test-strip.jpg'))" *>> film/_scratch/t1_test.log
python -X utf8 film/_scratch/check_count.py *>> film/_scratch/t1_test.log
