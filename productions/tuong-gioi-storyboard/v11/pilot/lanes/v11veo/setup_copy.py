"""Copy v11pveo driver into v11veo lane; seed running_spent=10 (b11 already spent)."""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "v11pveo"
for name in ["lane.py", "flow_v10_drive.js", "goto_home.js", "build_prompts.py"]:
    shutil.copy2(SRC / name, HERE / name)
    print("copied", name)
(HERE / "prompts").mkdir(exist_ok=True)
(HERE / "running_spent.txt").write_text("10\n", encoding="utf-8")
print("seeded running_spent=10")
