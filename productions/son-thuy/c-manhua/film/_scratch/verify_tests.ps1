$ErrorActionPreference = "Continue"
Set-Location (Join-Path $PSScriptRoot "..\..")
python -X utf8 -c "import sys; sys.path.insert(0,'film'); import assemble as A; from pathlib import Path; A.make_strip(Path('film/_scratch/t1_test.mp4'), Path('film/_scratch/t1_test-strip.jpg'))" *> film/_scratch/final_checks.txt
python -X utf8 film/_scratch/check_count.py *>> film/_scratch/final_checks.txt
python -X utf8 -c "import subprocess; r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','film/_scratch/t1_test.mp4','-filter_complex','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace'); t=r.stderr; print(t[t.rfind('Summary:'):])" *>> film/_scratch/final_checks.txt
python -X utf8 -c "import subprocess; r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','film/_scratch/pilot_test.mp4','-filter_complex','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace'); t=r.stderr; print('PILOT'); print(t[t.rfind('Summary:'):])" *>> film/_scratch/final_checks.txt
