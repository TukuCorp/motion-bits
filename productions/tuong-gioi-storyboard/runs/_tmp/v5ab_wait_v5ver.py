import time
from pathlib import Path
p = Path(r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard\v5-v5ver.md")
for i in range(6):
    if p.exists():
        print("FOUND", p, flush=True); break
    print(f"poll {i}: v5ver not yet", flush=True)
    time.sleep(120)
else:
    print("NOT-YET after 12 min", flush=True)
