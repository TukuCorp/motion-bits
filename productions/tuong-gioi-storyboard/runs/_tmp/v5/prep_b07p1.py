import shutil
from pathlib import Path
import cv2
SB = Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
probe = SB.parents[1] / "_mb/nb3probe/b07_edit.png"
out = SB / "panels/ink/poses/b07_p1.png"
if not out.exists() and probe.exists():
    ref = cv2.imread(str(SB / "panels/ink/b07.png"))
    im = cv2.imread(str(probe))
    # gen_poses.py does exactly this resize at queue end; doing it now so the pilot can use the existing probe edit
    cv2.imwrite(str(out), cv2.resize(im, (ref.shape[1], ref.shape[0]), interpolation=cv2.INTER_LANCZOS4))
    print("copied probe ->", out)
else:
    print("skip", out.exists(), probe.exists())
