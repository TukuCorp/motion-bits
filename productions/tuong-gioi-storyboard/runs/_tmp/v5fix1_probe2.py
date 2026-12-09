import cv2, numpy as np, os
ROOT = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard"
def gray(p):
    im = cv2.imread(os.path.join(ROOT,p), cv2.IMREAD_GRAYSCALE)
    return cv2.resize(im,(480,270)).astype(np.float32)
poses = {n: gray(f"panels/ink/poses/b07_{n}.png") for n in ("p2","p2a","p2b","p3")}
# chain crop: right-top quadrant
def crop(a): return a[0:140, 250:480]
def mad(a,b): return float(np.abs(crop(a)-crop(b)).mean())
for cid,targets in [("f18",("p2","p2a")),("f19",("p2a","p2b")),("f20",("p2b","p3"))]:
    cap = cv2.VideoCapture(os.path.join(ROOT,f"runs/ink/flow/{cid}_t1.mp4"))
    frames=[]
    while True:
        ok,f = cap.read()
        if not ok: break
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        frames.append(cv2.resize(g,(480,270)).astype(np.float32))
    cap.release()
    print(f"\n{cid} chain-region MAD")
    print(" t(sel)  " + "  ".join(f"{t:>5}" for t in targets))
    for i in range(0,96,6):
        print(f" {i/24:4.2f}  " + "  ".join(f"{mad(frames[i],poses[t]):5.1f}" for t in targets))
