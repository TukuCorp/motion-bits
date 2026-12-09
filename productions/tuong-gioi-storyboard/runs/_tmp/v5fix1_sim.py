import sys, json
sys.path.insert(0, r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard\runs\ink\tools")
import build_anim as B

def seq_of(beat):
    cfg = json.load(open(rf"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard\runs\ink\shots\{beat}.v5.config.json", encoding="utf-8"))
    seq = [{"img": cfg["panel"], "hold_frames": cfg["panel_hold_frames"], "blend": "cut"}]
    for p in cfg["poses"]:
        seq.append({k: p[k] for k in ("img","hold_frames","blend") if k in p} |
                   ({k: p[k] for k in ("tween_frames","blend_frames") if k in p}))
    return cfg, seq

cfg, seq = seq_of("b07")
def label(e): return e["img"].split("/")[-1]
for c in cfg["clips"]:
    s = int(round(c["start"]*30)); d = int(round(c["dur"]*30))
    for f in (s-1, s, s+d-1, s+d, s+d+1):
        cur, nxt, w = B.pose_frame_entry(seq, f)
        print(f"clip {c['src'].split('/')[-1]} f={f} cur={label(cur)} nxt={label(nxt) if nxt else None} w={w:.2f}")
    print()
cfg, seq = seq_of("b03")
starts=[0]
acc=cfg["panel_hold_frames"]
for p in cfg["poses"]:
    starts.append(acc); acc+=p["hold_frames"]
print("b03 entry starts:", starts, "total", acc)
for f in (11,12,25,45,46,63,64,87,88):
    cur,nxt,w = B.pose_frame_entry(seq,f)
    print(f" f={f} cur={label(cur)} nxt={label(nxt) if nxt else None} w={w:.2f}")
