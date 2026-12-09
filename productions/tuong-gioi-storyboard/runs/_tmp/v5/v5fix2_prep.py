import os, shutil, glob, subprocess, json
base = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard"
shots = os.path.join(base, "runs/ink/shots")
tmp = os.path.join(base, "runs/_tmp/v5")
os.makedirs(tmp, exist_ok=True)
for beat in ("b02", "b06", "b08"):
    for src in sorted(glob.glob(os.path.join(shots, beat + ".v5*"))):
        name = os.path.basename(src)
        rest = name[len(beat + ".v5"):]  # e.g. .mp4, _noov.mp4, .config.json, _k1.png
        dst = os.path.join(tmp, beat + ".v5_judged" + rest)
        shutil.copy2(src, dst)
        print("copied", name, "->", os.path.basename(dst))
# clip info + strips (12 frames at 3fps tile) for visual check
for cid in ("f35_t1", "f36_t1"):
    src = os.path.join(base, "runs/ink/flow", cid + ".mp4")
    dst = os.path.join(tmp, cid + "_strip.png")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", "fps=3,scale=480:270,tile=4x3", "-frames:v", "1", dst], check=True)
    print("strip", dst)
    info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=width,height,avg_frame_rate,nb_frames", "-show_entries", "format=duration", "-of", "json", src], text=True))
    print(cid, info)
# moon disc estimate on b08 panel: bright pixels (gray>200) in right-top quadrant, largest blob via simple bbox of bright cluster
import cv2, numpy as np
im = cv2.imread(os.path.join(base, "panels/ink/b08.png"), cv2.IMREAD_GRAYSCALE)
h, w = im.shape
roi = np.zeros_like(im); roi[int(h*0.02):int(h*0.60), int(w*0.55):] = 255
bright = ((im > 205) & (roi > 0)).astype(np.uint8) * 255
n, lab, stats, cent = cv2.connectedComponentsWithStats(bright, 8)
i = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
x, y, bw, bh, area = stats[i]
print(f"moon bbox px x={x} y={y} w={bw} h={bh} area={area} centroid={cent[i]} norm_center=({(x+bw/2)/w:.3f},{(y+bh/2)/h:.3f}) norm_rx={bw/2/w:.3f} norm_ry={bh/2/h:.3f}")
print(f"moon bbox norm x0={x/w:.3f} x1={(x+bw)/w:.3f} y0={y/h:.3f} y1={(y+bh)/h:.3f}")
