$ErrorActionPreference = "Continue"
Set-Location (Join-Path $PSScriptRoot "..\..")
python -X utf8 film/assemble.py --cuts c01,c02 --out film/_scratch/t1_test.mp4 *> film/_scratch/t1_test.log
python -X utf8 film/assemble.py --pilot-only *> film/_scratch/pilot_test.log
python -X utf8 film/assemble.py --cuts c01,c02,c04,c05,c06 --out film/_scratch/opening_test.mp4 *> film/_scratch/opening_test.log
python -X utf8 film/_scratch/verify_final.py
python -X utf8 film/_scratch/clean_txt.py
