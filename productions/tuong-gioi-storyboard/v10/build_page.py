"""Build v10/index.html from beats-v10.json + sketches/*.svg (storyboard page, mobile-first)."""
import html, json, pathlib

root = pathlib.Path("productions/tuong-gioi-storyboard/v10")
data = json.load(open(root / "beats-v10.json", encoding="utf-8"))
beats = data["beats"]
ACTS = [("Act 1 · Lời hứa và rơi xuống hồ", "b01", "b04"), ("Act 2 · Ba cõi", "b05", "b08"), ("Act 3 · Sơn – Thủy đại chiến", "b09", "b11"), ("Act 4 · Mở ấn", "b12", "b13"), ("Act 5 · Thơ", "b14", "b14")]
ROUTE = {"parallax": ("Parallax 2.5D", "0 cr", "#5d7a78"), "fx_overlay": ("Still + FX overlay", "0 cr", "#5d7a78"), "veo": ("Veo 3.1 Lite", "10 cr", "#e0693a")}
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


cards, last_act = [], None
for b in beats:
    act = act_of(b["id"])
    if act != last_act:
        cards.append(f'<h2>{e(act)}</h2>')
        last_act = act
    rname, cost, col = ROUTE[b["route"]]
    if b["route"] == "veo" and b.get("veo_model") == "fast":
        rname, cost = "Veo 3.1 Fast · EPIC", "~20 cr"
    tag = f'<span class="tag" style="border-color:{col};color:{col}">{rname} · {cost}</span>'
    nt = f'<p class="nt">Thẻ tên: <b>{e(b["name_tag"])}</b></p>' if b.get("name_tag") else ""
    el = f'<p class="nt">Nguyên tố: <b>{e(" / ".join(b["elemental"]))}</b></p>'
    veo = f'<p class="veo"><b>Veo:</b> {e(b["veo_motion_prompt"])}</p>' if b.get("veo_motion_prompt") else ""
    cards.append(f"""<article id="{b['id']}">
<img src="sketches/{b['id']}.svg" alt="Sketch {b['id']}: {e(b['title_vi'])}" loading="lazy">
<div class="body"><div class="hd"><span class="id">{b['id']}</span><span class="t">{b['start']:g}–{b['start']+b['dur']:g} s</span>{tag}</div>
<h3>{e(b['title_vi'])}</h3><p class="cap">{e(b['caption_vi'])}</p>
<dl><dt>Máy quay</dt><dd>{e(fmt(b['camera']))}</dd><dt>Lớp</dt><dd>{e(fmt(b['layers']))}</dd><dt>Chuyển động</dt><dd>{e(fmt(b['motion_notes']))}</dd><dt>Linh</dt><dd>{e(b['linh'])}</dd><dt>Nối từ cảnh trước</dt><dd>{e(b['link'])}</dd></dl>{nt}{veo}{el}</div></article>""")

veo_n = sum(1 for b in beats if b["route"] == "veo")
page = f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tưởng Giới – Đứa Con Trở Về (bản 90 s) — Storyboard v10</title>
<style>
:root{{--bg:#080b0e;--panel:#121a20;--line:#2a343b;--ink:#d9d2c0;--mut:#8c978f;--amber:#e8a24a}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,"Segoe UI",sans-serif}}
main{{max-width:1100px;margin:0 auto;padding:20px 16px 60px}}h1{{font-size:1.5rem;margin:.2em 0}}h2{{margin:2em 0 .6em;color:var(--amber);font-size:1.05rem;letter-spacing:.04em;text-transform:uppercase;border-bottom:1px solid var(--line);padding-bottom:.3em}}
.stats{{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}}.stat{{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:8px 14px}}.stat b{{display:block;font-size:1.3rem}}.stat span{{color:var(--mut);font-size:.8rem}}
article{{background:var(--panel);border:1px solid var(--line);border-radius:10px;margin:14px 0;overflow:hidden;display:grid;grid-template-columns:1fr}}
article img{{width:100%;height:auto;display:block;background:#000}}.body{{padding:12px 14px}}.hd{{display:flex;flex-wrap:wrap;gap:8px;align-items:center}}.id{{font-weight:700;color:var(--amber)}}.t{{color:var(--mut);font-size:.85rem}}
.tag{{border:1px solid;border-radius:99px;padding:1px 9px;font-size:.75rem}}h3{{margin:.4em 0 .1em;font-size:1.05rem}}.cap{{margin:.1em 0 .6em;color:var(--mut)}}
dl{{display:grid;grid-template-columns:7.5em 1fr;gap:3px 10px;font-size:.85rem;margin:0}}dt{{color:var(--mut)}}dd{{margin:0;overflow-wrap:anywhere}}.nt,.veo{{font-size:.85rem;margin:.6em 0 0;overflow-wrap:anywhere}}
@media(min-width:820px){{article{{grid-template-columns:1.1fr 1fr}}}}@media(max-width:480px){{dl{{grid-template-columns:1fr}}dt{{margin-top:4px}}}}
</style></head><body><main>
<h1>Tưởng Giới – Đứa Con Trở Về (bản 90 s)</h1>
<p style="color:var(--mut);margin:0">Storyboard v10 · 90 s · cốt truyện v8 kéo dài, look painterly torchlight từ clip tham chiếu · phác thảo SVG, chưa phải hình cuối</p>
<div class="stats"><div class="stat"><b>{len(beats)}</b><span>nhịp</span></div><div class="stat"><b>{sum(b['dur'] for b in beats):g} s</b><span>tổng</span></div><div class="stat"><b>{veo_n}</b><span>nhịp Veo</span></div><div class="stat"><b>{data["credit_summary"]["first_takes_cr"]} cr</b><span>+ 20 cr dự phòng (trần {data["credit_summary"]["total_cap_cr"]})</span></div></div>
{''.join(cards)}
</main></body></html>"""
(root / "index.html").write_text(page, encoding="utf-8")
print("wrote", root / "index.html", len(page))

