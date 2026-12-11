import cv2, numpy as np, sys
a = cv2.imread(sys.argv[1], cv2.IMREAD_COLOR)
b = cv2.imread(sys.argv[2], cv2.IMREAD_COLOR)
if b.shape != a.shape:
    b = cv2.resize(b, (a.shape[1], a.shape[0]), interpolation=cv2.INTER_LANCZOS4)
diff = np.abs(a.astype(int) - b.astype(int)).max(axis=2)
print(f"changed_frac(>18)={float((diff>18).mean()):.4f} meanabs={float(diff.mean()):.2f} max={int(diff.max())}")
