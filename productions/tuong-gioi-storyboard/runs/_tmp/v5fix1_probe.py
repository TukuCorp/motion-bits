import cv2, numpy as np, os
ROOT = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard"
def gray(p, w=480):
    im = cv2.imread(os.path.join(ROOT,p), cv2.IMREAD_GRAYSCALE)
    return cv2.resize(im,(w,270)).astype(np.float32)
poses = {n: gray(f"panels/ink/poses/b07_{n}.png") for n in ("p1","p2","p2a","p2b","p3")}
panel = gray("panels/ink/b07.png")
def mad(a,b): return float(np.abs(a-b).mean())
for cid in ("f17","f18","f19","f20"):
    cap = cv2.VideoCapture(os.path.join(ROOT,f"runs/ink/flow/{cid}_t1.mp4"))
    frames=[]
    while True:
        ok,f = cap.read()
        if not ok: break
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        frames.append(cv2.resize(g,(480,270)).astype(np.float32))
    cap.release()
    print(f"\n{cid} n={len(frames)}")
    for label,idxs in [("first",[0,6,12,24]),("last",[len(frames)-1,len(frames)-13,len(frames)-25])]:
        for i in idxs:
            t=i/24.0
            scores={k:round(mad(frames[i],v),1) for k,v in poses.items()}
            scores["panel"]=round(mad(frames[i],panel),1)
            best=min(scores,key=scores.get)
            print(f"  {label} frame {i} t={t:.2f}s best={best} {scores}")
    # consecutive step sizes (find quiet head/tail and big moves)
    steps=[float(np.abs(frames[i+1]-frames[i]).mean()) for i in range(len(frames)-1)]
    print("  step quartiles t:", [round(float(np.median(steps[max(0,i-6):i+6])),2) for i in range(0,len(steps),12)])
