import pathlib, subprocess, sys
lane = pathlib.Path(__file__).resolve().parent
src = (lane / "nb3_drive.js").read_text(encoding="utf-8")
wrapped = pathlib.Path("C:/Users/tukum/AppData/Local/Temp/v11sheets_drive_wrapped.mjs")
wrapped.write_text("async function __main(files,page,snapshot,ref){\n" + src + "\n}\n", encoding="utf-8")
r = subprocess.run(["node", "--check", str(wrapped)], capture_output=True, text=True, encoding="utf-8", errors="replace")
print(r.stdout, r.stderr)
print("rc", r.returncode)
sys.exit(r.returncode)
