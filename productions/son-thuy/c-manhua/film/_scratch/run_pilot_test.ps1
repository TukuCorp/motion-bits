$ErrorActionPreference = "Continue"
Set-Location (Join-Path $PSScriptRoot "..\..")
python -X utf8 film/assemble.py --pilot-only *> film/_scratch/pilot_test.log
"exit=$LASTEXITCODE" | Out-File -Append film/_scratch/pilot_test.log
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of default=nw=1 film/_scratch/work/mix.wav *>> film/_scratch/pilot_test.log
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of default=nw=1 film/_scratch/pilot_test.mp4 *>> film/_scratch/pilot_test.log
