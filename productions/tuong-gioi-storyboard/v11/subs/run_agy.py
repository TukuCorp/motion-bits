"""Run agy headless (same invocation as productions/tuong-gioi-storyboard/subtitles/run_subs.py)
to write Vietnamese verse into agy_raw.json. Usage: python -X utf8 run_agy.py [prompt_txt] [out_json]
"""
import subprocess, shutil, sys, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
prompt_file = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "agy_prompt.txt"
out_file = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "agy_raw.json"
log_file = HERE / "agy_run.log"

AGY = shutil.which("agy.exe") or shutil.which("agy")
if not AGY:
    raise SystemExit("agy not found on PATH")
prompt = prompt_file.read_text(encoding="utf-8")
print(f"agy={AGY} prompt={prompt_file} chars={len(prompt)}", flush=True)
r = subprocess.run(
    [AGY, "-p", prompt, "--dangerously-skip-permissions", "--print-timeout", "900s"],
    cwd=HERE, capture_output=True, text=True, encoding="utf-8", errors="replace",
)
combined = (r.stdout or "") + "\n[stderr]\n" + (r.stderr or "")
log_file.write_text(combined, encoding="utf-8")
print(combined[-3000:], flush=True)
print(f"exit={r.returncode} out_exists={out_file.exists()}", flush=True)
if out_file.exists():
    try:
        d = json.loads(out_file.read_text(encoding="utf-8"))
        print(f"couplets={len(d.get('couplets', []))} lullaby_vi={len(d.get('lullaby', {}).get('vi', []))}", flush=True)
    except Exception as e:
        print(f"JSON PARSE FAIL: {e}", flush=True)
if "429" in combined or "quota" in combined.lower() and "exceed" in combined.lower():
    print("AGY_CAPPED_SUSPECT", flush=True)
