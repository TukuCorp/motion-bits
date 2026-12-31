"""Previs to film: Omni 1.2 Flash in Flow restyles a previs clip with reference sheets (video-to-video), 360p draft plus Flow's free upscale; --res 720p renders at full size for 3 credits a second.

  python -X utf8 scripts/omni.py --video previs.mp4 --ref son.png thuy.png place.png --prompt @p.txt --seconds 10 --out takes/b1.mp4 [--dry-run]

Uses the banana skill's browser steps, lock and ledger (~/.banana/ledger.jsonl, one for every project on this machine; it holds private chat links, so it stays out of this public repo). The user lifted the 330 credit cap on 2026-12-23; every take is still logged and the live price is checked.
"""
import argparse, json, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/skills/banana/scripts"))
import assets, flow  # noqa: E402
from flow import Stop  # noqa: E402

CAP, PROJECT, MODEL, ACCT = float("inf"), "son-thuy", "Omni 1.2 Flash", 1
HOME = f"https://flow.google.com/u/{ACCT}/"
LABELS = ["1080p Upscaled", "720p Upscaled", "720p Original size", "360p Original size"]


def bought(out):
    """The ledger row of a take already paid for under this file name, or None."""
    return next((r for r in reversed(flow.rows()) if r["kind"] == "video" and Path(r["out"]).resolve() == Path(out).resolve()), None)


def run(a):
    prompt = Path(a.prompt[1:]).read_text(encoding="utf-8").strip() if a.prompt.startswith("@") else a.prompt
    files = flow.stage(([a.video] if a.video else []) + a.ref)
    want = a.seconds if a.seconds <= 10 else {11: 12, 12: 14, 13: 16, 14: 18, 15: 20}[a.seconds]
    if a.res == "720p":
        want *= 3  # stops on any other price, so a wrong guess costs nothing
    mode = ("Video-to-Video Editing: the attached video is the SOURCE video to edit, the attached images are reference images" if a.video
            else "Reference-to-video: the attached images are reference images")
    full = f"Make exactly ONE video with Omni Flash 1.2, {a.seconds} seconds, {a.res}, 16:9, one output, using {mode}. Pass this prompt through word for word: {prompt}"
    with flow.one_tab(HOME) as tab:
        if not a.dry_run and bought(a.out):  # asked while holding the browser lock, so a run that waited its turn cannot buy the same take again
            raise Stop(f"{Path(a.out).name} was already bought; nothing spent")
        s = flow.step(tab, "video_start", 420, home=HOME, inputs=files, prompt=full, model=MODEL)
        if not s["submitted"]:
            raise Stop(f"only {s['attached']} of {s['want']} files attached; nothing spent")
        q = flow.step(tab, "video_quote", 300)["question"]
        print(q[-600:], file=sys.stderr)
        try:
            price, used = flow.quote(q, MODEL), flow.spent(a.project)
            if price != want:
                raise Stop(f"price {price}, expected {want} ({a.res})")
            if used + price > a.cap:
                raise Stop(f"costs {price}; project has spent {used} of {a.cap}")
        except Stop as e:
            flow.step(tab, "decide", 90, decision="Reject")
            raise Stop(f"{e}. Rejected, nothing spent")
        if a.dry_run:
            flow.step(tab, "decide", 90, decision="Reject")
            return {"dry_run": True, "price": price, "spent_so_far": used}
        # Logged before the click: if the browser dies in between, the ledger may count a take that never started, but it never misses one that was paid for.
        flow.log(kind="video", project=a.project, out=str(a.out), credits=price, account=ACCT, chat=s["url"], model=MODEL)
        flow.step(tab, "decide", 90, decision="Approve")
        before = flow.listing(".mp4")
        g = flow.step(tab, "video_get", 900, reopened=False, labels=LABELS)
        raw = flow.new_file(before, ".mp4")
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(raw), a.out)
    return {**assets.check(a.out), "price": price, "project_spent": used + price, "label": g["label"], "chat": s["url"]}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--video"); p.add_argument("--ref", nargs="*", default=[]); p.add_argument("--prompt", required=True)
    p.add_argument("--seconds", type=int, required=True); p.add_argument("--out", required=True); p.add_argument("--dry-run", action="store_true")
    p.add_argument("--res", choices=["360p", "720p"], default="360p"); p.add_argument("--project", default=PROJECT); p.add_argument("--cap", type=float, default=CAP)
    try:
        print(json.dumps(run(p.parse_args())))
    except (Stop, ValueError) as e:
        print(json.dumps({"stopped": str(e)})); sys.exit(2)
