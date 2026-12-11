"""Build v11/index.html from beats-v11.json + sketches/*.svg (storyboard page, mobile-first)."""
import html, json, pathlib

root = pathlib.Path("productions/tuong-gioi-storyboard/v11")
data = json.load(open(root / "beats-v11.json", encoding="utf-8"))
beats = data["beats"]
ACTS = [("Act 1 · Lời hứa và đêm giỗ", "b01", "b03"), ("Act 2 · Ba cõi", "b04", "b06"), ("Act 3 · Thạch Sanh", "b07", "b08"), ("Act 4 · Sơn – Thủy đại chiến", "b09", "b11r"), ("Act 5 · Mở ấn · Thẻ thơ", "b12", "b13")]
ROUTE = {"veo": ("Veo 3.1 Lite · 10 cr", "#e0693a"), "painting": ("Tranh tĩnh + chớp sét · 0 cr", "#5d7a78"), "card": ("Thẻ thơ · 0 cr", "#5d7a78")}
PILOT = {"b07", "b11"}
WHY = [
    "R1 · Nhịp giữ nguyên: một tranh tích hợp duy nhất có Linh trong đó, không ghép lớp nhân vật rời rạc.",
    "R2 · Linh chủ động: Linh ở điểm một phần ba, nhìn 3/4 và gây ra hoặc đáp lại hành động ở mỗi nhịp.",
    "R3 · Mọi thân thể đều có động tác: đối thủ có chuỗi vung–đánh–thu người, không đứng như tượng.",
    "R4 · Kết cục là hậu quả thật: khung cuối khác rõ khung đầu, không quay lại tư thế bắt đầu.",
    "R5 · Prompt Veo đầy đủ: LOCK + MOTION ba pha 0–2 s / 2–4 s / 4–8 s, không một câu chung chung.",
]
e = html.escape


def act_of(i):
    for name, a, b in ACTS:
        if a <= i <= b:
            return name
    return ""


def fmt(v):
    if isinstance(v, dict):
        return " · ".join(f"{k}: {x}" for k, x in v.items())
    if isinstance(v, list):
        return " / ".join(str(x) for x in v)
    return str(v)


def rows(b):
    st = b.get("staging") or {}
    linh = e(b["action_verb"])
    if st:
        linh += e(f" — {st.get('linh_pos', '')} · {st.get('linh_height_pct', '')}% khung hình · {st.get('facing', '')}")
    out = [f"<dt>Linh làm gì</dt><dd>{linh}</dd>", f"<dt>Những người khác</dt><dd>{e(b['others_motion'])}</dd>", f"<dt>Máy quay</dt><dd>{e(fmt(b['camera']))}</dd>"]
    mot = (b.get("veo_prompt") or {}).get("motion") or {}
    for key, label in (("anticipation_0_2s", "Veo 0–2 s"), ("impact_2_4s", "Veo 2–4 s"), ("follow_through_4_8s", "Veo 4–8 s")):
        if mot.get(key):
            out.append(f"<dt>{label}</dt><dd>{e(mot[key])}</dd>")
    if not mot and b.get("motion_notes"):
        out.append(f"<dt>Chuyển động</dt><dd>{e(b['motion_notes'])}</dd>")
    if b.get("end_frame_delta_en"):
        out.append(f"<dt>Kết cục</dt><dd>{e(b['end_frame_delta_en'])}</dd>")
    sfx = " · ".join(f"{s['t']:g} s {s['type']}" for s in b.get("sfx", []))
    music = e(b["music_note"]) + (e(f" — SFX: {sfx}") if sfx else "")
    out.append(f"<dt>Âm nhạc</dt><dd>{music}</dd>")
    out.append(f"<dt>Nối từ cảnh trước</dt><dd>{e(b['link'])}</dd>")
    return "".join(out)


cards, last_act = [], None
for b in beats:
    act = act_of(b["id"])
    if act != last_act:
        cards.append(f'<h2>{e(act)}</h2>')
        last_act = act
    rname, col = ROUTE[b["route"]]
    tag = f'<span class="tag" style="border-color:{col};color:{col}">{e(rname)}</span>'
    if b["id"] in PILOT:
        tag += '<span class="tag pilot">PILOT</span>'
    nt = f'<p class="nt">Thẻ tên: <b>{e(b["name_tag"])}</b></p>' if b.get("name_tag") else ""
    el = f'<p class="nt">Nguyên tố: <b>{e(" / ".join(b["elemental"]))}</b></p>' if b.get("elemental") else ""
    cards.append(f"""<article id="{b['id']}">
<img src="sketches/{b['id']}.svg" alt="Sketch {b['id']}: {e(b['title_vi'])}" loading="lazy">
<div class="body"><div class="hd"><span class="id">{b['id']}</span><span class="t">{b['start']:g}–{b['start']+b['dur']:g} s</span>{tag}</div>
<h3>{e(b['title_vi'])}</h3><p class="cap">{e(b['caption_vi'])}</p>
<dl>{rows(b)}</dl>{nt}{el}</div></article>""")

veo_n = sum(1 for b in beats if b["route"] == "veo")
cs = data["credit_summary"]
dur_by_id = {b["id"]: b["dur"] for b in beats}
ts_dur = sum(dur_by_id[i] for i in ("b07", "b08"))
st_dur = sum(dur_by_id[i] for i in ("b09", "b10", "b11", "b11r"))
why = "".join(f"<li>{e(x)}</li>" for x in WHY)
page = f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tưởng Giới – Đứa Con Trở Về (bản 90 s) — Storyboard v11</title><meta name="claude:search" content="Storyboard for a 90-second painterly animated teaser: 15 beat cards, each with an SVG thumbnail sketch, the heroine's action, three-phase motion notes, the aftermath and the music cue. Dark, mobile-first page in Vietnamese. A shot list or animatic plan.">
<style>
:root{{--bg:#080b0e;--panel:#121a20;--line:#2a343b;--ink:#d9d2c0;--mut:#8c978f;--amber:#e8a24a}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,"Segoe UI",sans-serif}}
main{{max-width:1100px;margin:0 auto;padding:20px 16px 60px}}h1{{font-size:1.5rem;margin:.2em 0}}h2{{margin:2em 0 .6em;color:var(--amber);font-size:1.05rem;letter-spacing:.04em;text-transform:uppercase;border-bottom:1px solid var(--line);padding-bottom:.3em}}
.stats{{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}}.stat{{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:8px 14px}}.stat b{{display:block;font-size:1.3rem}}.stat span{{color:var(--mut);font-size:.8rem}}
.why{{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:4px 16px 12px;margin:14px 0}}.why h2{{margin:.8em 0 .4em}}.why ul{{margin:0;padding-left:1.2em}}.why li{{font-size:.9rem;margin:.35em 0;overflow-wrap:anywhere}}
article{{background:var(--panel);border:1px solid var(--line);border-radius:10px;margin:14px 0;overflow:hidden;display:grid;grid-template-columns:1fr}}
article img{{width:100%;height:auto;display:block;background:#000}}.body{{padding:12px 14px}}.hd{{display:flex;flex-wrap:wrap;gap:8px;align-items:center}}.id{{font-weight:700;color:var(--amber)}}.t{{color:var(--mut);font-size:.85rem}}
.tag{{border:1px solid;border-radius:99px;padding:1px 9px;font-size:.75rem}}.tag.pilot{{background:#e0693a;border-color:#e0693a;color:#fff;font-weight:700}}h3{{margin:.4em 0 .1em;font-size:1.05rem}}.cap{{margin:.1em 0 .6em;color:var(--mut)}}
dl{{display:grid;grid-template-columns:7.5em 1fr;gap:3px 10px;font-size:.85rem;margin:0}}dt{{color:var(--mut)}}dd{{margin:0;overflow-wrap:anywhere}}.nt{{font-size:.85rem;margin:.6em 0 0;overflow-wrap:anywhere}}
@media(min-width:820px){{article{{grid-template-columns:1.1fr 1fr}}}}@media(max-width:480px){{dl{{grid-template-columns:1fr}}dt{{margin-top:4px}}}}
</style></head><body><main>
<h1>Tưởng Giới – Đứa Con Trở Về (bản 90 s)</h1>
<p style="color:var(--mut);margin:0">Storyboard v11 · 90 s · phác thảo SVG, chưa phải hình cuối</p>
<div class="stats"><div class="stat"><b>{len(beats)}</b><span>nhịp</span></div><div class="stat"><b>{sum(b['dur'] for b in beats):g} s</b><span>tổng</span></div><div class="stat"><b>{veo_n}</b><span>take Veo</span></div><div class="stat"><b>{cs["total_cap_cr"]} cr trần</b><span>{cs["first_takes_cr"]} + {cs["retake_reserve_cr"]} dự phòng</span></div><div class="stat"><b>{data["bpm"]} BPM</b><span>tiết tấu</span></div><div class="stat"><b>Hành động {ts_dur + st_dur:g} s</b><span>Thạch Sanh {ts_dur:g} · Sơn–Thủy {st_dur:g}</span></div></div>
<section class="why"><h2>Vì sao v11 khác v10</h2><ul>{why}</ul></section>
{''.join(cards)}
</main></body></html>"""
(root / "index.html").write_text(page, encoding="utf-8")
print("wrote", root / "index.html", len(page))
