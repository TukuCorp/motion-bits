import subprocess, sys, os
# usage: sheet.py <mp4> <out_strip> <crop_out_or_-> x0,y0,x1,y1 (fractions, 0-1)
mp4, strip, cropout = sys.argv[1], sys.argv[2], sys.argv[3]
base = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard"
def run(args):
    subprocess.run(args, check=True, cwd=base)
run(["ffmpeg", "-y", "-v", "error", "-i", mp4, "-vf", "fps=2.4,scale=480:270,tile=4x3", "-frames:v", "1", strip])
print("strip", strip)
if cropout != "-":
    x0, y0, x1, y1 = [float(v) for v in sys.argv[4].split(",")]
    # probe size
    import json
    info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "json", mp4 if os.path.isabs(mp4) else os.path.join(base, mp4)], text=True))
    W = info["streams"][0]["width"]; H = info["streams"][0]["height"]
    cw, ch = int((x1-x0)*W), int((y1-y0)*H)
    vf = f"fps=6,crop={cw}:{ch}:{int(x0*W)}:{int(y0*H)},scale=480:-1,tile=4x3"
    run(["ffmpeg", "-y", "-v", "error", "-i", mp4, "-vf", vf, "-frames:v", "1", cropout])
    print("cropstrip", cropout, cw, ch)
