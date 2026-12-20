$ErrorActionPreference = "Continue"
Set-Location (Join-Path $PSScriptRoot "..\..")
python -X utf8 -c "import sys; sys.path.insert(0,'film'); import assemble as A; from pathlib import Path; A.make_strip(Path('film/_scratch/t1_test.mp4'), Path('film/_scratch/t1_test-strip.jpg')); A.make_strip(Path('film/_scratch/pilot_test.mp4'), Path('film/_scratch/pilot_test-strip.jpg'))" *> film/_scratch/strips.log
python -X utf8 film/_scratch/clean_txt.py
