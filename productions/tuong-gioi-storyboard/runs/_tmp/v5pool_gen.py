import csv, pathlib
SB = pathlib.Path(__file__).resolve().parents[2]
SUF = "Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style."
P = "panels/ink/"
PO = P + "poses/"
rows = [
 ("f01","b01",P+"b01.png",PO+"b01_p1.png","omni-flash-360p-4s","The sorcerer's gripping hand draws back from the young man's head toward his own chest, fingers curling closed as he gathers energy, the young man staying still."),
 ("f02","b01",PO+"b01_p1.png",PO+"b01_p2.png","omni-flash-360p-4s","The sorcerer thrusts his open hand forward toward the young man, dark smoke bursting outward from his palm toward the young man's face."),
 ("f03","b02",P+"b02.png",PO+"b02_p1.png","omni-flash-360p-4s","The small white goose-feather shadows cast on the mosquito net drift slowly downward and spread slightly apart."),
 ("f04","b02",P+"b02.png",PO+"b02_p2.png","omni-flash-360p-4s","The shadow princess on the mosquito net raises one hand and lets more white feathers fall from her fingers."),
 ("f05","b03",P+"b03.png",PO+"b03_p1a.png","omni-flash-360p-4s","Linh pushes up off her desk and rises from her lean to standing straighter, her hand lifting off the desktop."),
 ("f06","b03",PO+"b03_p1a.png",PO+"b03_p1.png","omni-flash-360p-4s","Linh straightens fully upright and squares her shoulders toward the teacher."),
 ("f07","b03",PO+"b03_p1.png",PO+"b03_p1b.png","omni-flash-360p-4s","Linh leans forward over her desk again and begins raising her right arm to point."),
 ("f08","b03",PO+"b03_p1b.png",PO+"b03_p2.png","omni-flash-360p-4s","Linh extends her raised arm fully and points her finger toward the teacher at the blackboard."),
 ("f09","b03",PO+"b03_p2.png",PO+"b03_p3.png","omni-flash-360p-4s","Linh's pointing arm lowers a fraction as she leans back and her hand comes down onto the desk."),
 ("f10","b03",P+"b03.png",PO+"b03_p4.png","omni-flash-360p-4s","Linh straightens from her lean on the desk and clenches her fist at her side, facing the teacher."),
 ("f11","b04",P+"b04.png",PO+"b04_p1.png","omni-flash-360p-4s","Linh bows her head lower over the teal bead necklace clasped in both hands."),
 ("f12","b05",P+"b05.png",PO+"b05_p1.png","omni-flash-360p-4s","Linh tips backward off balance through the air, both arms flung upward and her hair lifting."),
 ("f13","b05",PO+"b05_p1.png",PO+"b05_p2.png","omni-flash-360p-4s","Linh tumbles backward and turns upside down in mid-air, knees tucking and hair streaming upward."),
 ("f14","b05",PO+"b05_p2.png",PO+"b05_p3.png","omni-flash-360p-4s","Linh completes her tumble head-first with arms stretching down toward the stream of coins below."),
 ("f15","b06",P+"b06.png",PO+"b06_p1.png","omni-flash-360p-4s","The eldest giant turtle lifts its lowered head slightly higher and opens its glowing teal eyes wider toward Linh."),
 ("f16","b06",P+"b06.png",PO+"b06_p2.png","omni-flash-360p-4s","Linh rises onto her tiptoes and reaches both hands higher toward the small shell offered by the eldest turtle."),
 ("f17","b07",PO+"b07_p1.png",PO+"b07_p2.png","omni-flash-360p-4s","The iron chain lifts from its slack hanging loop beside the cart and swings upward into a wide arc toward the bandits."),
 ("f18","b07",PO+"b07_p2.png",PO+"b07_p2a.png","omni-flash-360p-4s","The looping chain contracts and swings clockwise, its arc tightening toward the two bandits."),
 ("f19","b07",PO+"b07_p2a.png",PO+"b07_p2b.png","omni-flash-360p-4s","The chain loop tightens further and whips clockwise toward the nearest bandit."),
 ("f20","b07",PO+"b07_p2b.png",PO+"b07_p3.png","omni-flash-360p-4s","The chain snaps out of its loop into a straight line aimed at the nearest bandit, stopping before contact."),
 ("f21","b07",PO+"b07_p2.png",PO+"b07_p3.png","veo-lite-8s","The looping chain unwraps clockwise and snaps straight toward the nearest bandit, stopping just before contact."),
 ("f22","b08",P+"b08.png",PO+"b08_p1.png","omni-flash-360p-4s","The pale moon-lady silhouette inside the full moon drifts slightly upward, her trailing gown hem flowing behind her."),
 ("f23","b09a",P+"b09a.png",PO+"b09a_p1.png","omni-flash-360p-4s","Thach Sanh draws his raised axe back behind his head and coils his body to strike at the serpent demon."),
 ("f24","b09a",PO+"b09a_p1.png",PO+"b09a_p2.png","omni-flash-360p-4s","Thach Sanh swings the axe down diagonally from behind his head toward the serpent demon."),
 ("f25","b09b",P+"b09b.png",PO+"b09b_p1.png","omni-flash-360p-4s","Son Tinh raises both arms higher as the great rock peak beside him begins rising upward."),
 ("f26","b09b",PO+"b09b_p1.png",PO+"b09b_p2.png","omni-flash-360p-4s","The mountain peak rises higher above the waves while the curling wave crashes against its base."),
 ("f27","b09c",P+"b09c.png",PO+"b09c_p1.png","omni-flash-360p-4s","The phoenix above the heroes beats its spread wings downward once, wingtips sweeping lower."),
 ("f28","b10",P+"b10.png",PO+"b10_p1.png","omni-flash-360p-4s","The sealed golden turtle's closed eye slowly opens halfway, its lid lifting."),
 ("f29","b10",PO+"b10_p1.png",PO+"b10_p2.png","omni-flash-360p-4s","The golden turtle's half-open eye opens fully and begins to glow."),
 ("f30","b11",P+"b11.png",PO+"b11_p1.png","omni-flash-360p-4s","Linh's eye blinks shut, the upper lid lowering over the eye while the teal tear stays on the lower lid."),
 ("f31","b11",P+"b11.png",PO+"b11_p2.png","omni-flash-360p-4s","The teal tear slides off Linh's lower lid and falls downward below the eye."),
 ("f32","b12",P+"b12.png",PO+"b12_p1.png","omni-flash-360p-4s","The tiny teal sprout beside the stone grows taller and opens a second small leaf upward."),
]
cols = ["id","beat","start_png","end_png","model","prompt","take","status","credits","account","out"]
outp = SB/"runs/tools/flow_queue.tsv"
with open(outp,"w",newline="",encoding="utf-8") as fh:
    w=csv.writer(fh,delimiter="\t")
    w.writerow(cols)
    for rid,beat,s,e,model,prompt in rows:
        st = "queued" if (SB/s).exists() and (SB/e).exists() else "needs_end"
        w.writerow([rid,beat,s,e,model,prompt+" "+SUF,"1",st,"","",f"runs/ink/flow/{rid}_t1.mp4"])
print("wrote",outp,len(rows))

new_deltas = {
 "b02_p1.png":"the small white goose-feather shadows on the mosquito net have drifted lower and spread slightly apart, everything else identical.",
 "b02_p2.png":"the shadow princess cast on the mosquito net raises one hand, scattering more white feathers falling from her fingers, everything else identical.",
 "b04_p1.png":"Linh bows her head lower over the teal bead necklace and presses the beads tighter in both clasped hands, everything else identical.",
 "b06_p2.png":"tiny Linh rises onto her tiptoes and reaches both hands higher toward the small shell offered by the eldest turtle, everything else identical.",
 "b08_p1.png":"the pale moon-lady silhouette inside the full moon has drifted slightly upward, her trailing gown hem flowing behind her, everything else identical.",
 "b09c_p1.png":"the phoenix above the heroes beats its spread wings downward, wingtips swept lower, everything else identical.",
 "b11_p2.png":"the teal tear has fallen from the lower lid to below the eye, the open eye otherwise identical.",
 "b12_p1.png":"the tiny teal sprout beside the stone has grown taller with a second small leaf opened upward, everything else identical.",
}
pq = SB/"runs/tools/pose-queue.tsv"
with open(pq,encoding="utf-8") as fh: existing=list(csv.DictReader(fh,delimiter="\t"))
have={r["out"].split("/")[-1] for r in existing}
lastwin=max(int(r["window"]) for r in existing)
added=[]
need=[]
for rid,beat,s,e,model,prompt in rows:
    st = "queued" if (SB/s).exists() and (SB/e).exists() else "needs_end"
    if st=="needs_end": need.append(e)
for e in sorted(set(need)):
    fn=e.split("/")[-1]
    if fn not in have:
        beat=fn.split("_")[0]
        added.append({"window":str(lastwin+1),"beat":beat,"out":"poses/"+fn,"delta":new_deltas[fn]})
if added:
    with open(pq,"a",newline="",encoding="utf-8") as fh:
        w=csv.DictWriter(fh,delimiter="\t",fieldnames=["window","beat","out","delta"])
        for r in added: w.writerow(r)
print("pose-queue window",lastwin+1,"added",len(added),[a["out"] for a in added])
