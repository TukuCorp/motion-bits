import json
from pathlib import Path
LANE = Path(__file__).resolve().parent
prompt = (LANE / "prompt_probe.txt").read_text(encoding="utf-8").strip()
job = {
    "step": "probe_prep",
    "promptText": prompt,
    "inputs": [
        "C:/Users/tukum/AppData/Local/Temp/probe_v7_03_start.png",
        "C:/Users/tukum/AppData/Local/Temp/probe_v7_03_end.png",
    ],
}
Path("C:/Users/tukum/AppData/Local/Temp/flow_job.json").write_text(json.dumps(job), encoding="utf-8")
print("job written", len(prompt))
