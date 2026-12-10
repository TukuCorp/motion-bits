"""Copy referenced site/img assets to v8/archive/img and inject collapsed archive into v8/index.html."""
import re
import shutil
from pathlib import Path

ROOT = Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
SITE_HTML = ROOT / "site" / "index.html"
SITE_IMG = ROOT / "site" / "img"
V8_HTML = ROOT / "v8" / "index.html"
ARCH_IMG = ROOT / "v8" / "archive" / "img"

SECTIONS = [
    ("why", "Why v1–v3 missed"),
    ("spine", "Story spine (old, 12 beats)"),
    ("board", "Beat board (old, 3 styles)"),
    ("highlight", "Highlight · Legends assemble (old line-up)"),
    ("bible", "Style bibles (v4)"),
    ("subs", "Subtitles · lời dẫn (v4)"),
    ("music", "Score · nhạc theo nhịp truyện (v4)"),
    ("runbook", "Run book · Sonnet tonight (v4)"),
    ("tonight", "Tonight · hill-climb run (v4)"),
]

ARCH_CSS = """
/* Archived old storyboard (closed by default) */
details.archive{margin-top:42px;border-top:1px solid var(--line);padding-top:14px}
details.archive>summary,details.arch-sec>summary{cursor:pointer;list-style:none;display:flex;align-items:center;gap:8px;color:var(--mute);font-size:14px;font-weight:600;padding:10px 4px;border-top:1px solid var(--line)}
details.archive>summary{border-top:0;font-size:15px}
details.archive>summary::-webkit-details-marker,details.arch-sec>summary::-webkit-details-marker{display:none}
details.archive>summary::before,details.arch-sec>summary::before{content:"▸";color:var(--mute);transition:transform .15s;flex:none}
details.archive[open]>summary::before,details.arch-sec[open]>summary::before{transform:rotate(90deg)}
.arch-note{margin:4px 0 14px;font-size:13.5px;color:var(--mute);background:var(--card);border:1px solid var(--line);border-left:3px solid var(--mute);border-radius:0 8px 8px 0;padding:10px 14px}
.arch-body{padding:12px 0 18px;font-size:13.5px}
.arch-body img{display:block;max-width:100%}
.arch-body .wrap{max-width:100%;padding:0}
.arch-body h2{display:none}
.arch-body .sub{color:var(--mute);margin:0 0 14px;font-size:13px}
.arch-body .diags,.arch-body .bible,.arch-body .motifs,.arch-body .arr2,.arch-body .policy,.arch-body .brief,.arch-body .two{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}
.arch-body .diag,.arch-body .bib,.arch-body .beat,.arch-body .motif,.arch-body .arr2 div,.arch-body .policy div,.arch-body .brief div,.arch-body .curvebox,.arch-body .ph2,.arch-body .nstep,.arch-body .subc{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px;min-width:0}
.arch-body .diag img{border-radius:6px;margin-bottom:8px;aspect-ratio:16/8;object-fit:cover;width:100%}
.arch-body .bar{display:grid;grid-template-columns:82px 1fr 30px;gap:6px;align-items:center;font-size:12px;color:var(--mute);margin:3px 0}
.arch-body .bar b{height:6px;background:var(--chip);border-radius:9px;overflow:hidden}.arch-body .bar i{display:block;height:100%;background:linear-gradient(90deg,#e05a47,#d6a243)}.arch-body .bar em{font-style:normal;color:var(--ink)}
.arch-body .root{border-left:3px solid #e05a47;background:var(--card);padding:10px 14px;border-radius:0 8px 8px 0;margin-top:12px;font-size:13px}
.arch-body .tl{display:flex;height:38px;border-radius:8px;overflow:hidden;gap:2px}
.arch-body .seg{display:grid;place-items:center;color:#0d0f12;font-weight:700;text-decoration:none;font-size:11px;min-width:0}
.arch-body .ticks{display:flex;justify-content:space-between;color:var(--mute);font-size:11px;margin-top:4px}
.arch-body .legend{display:flex;gap:12px;flex-wrap:wrap;margin-top:8px;font-size:12px;color:var(--mute)}.arch-body .legend i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:4px;vertical-align:-1px}
.arch-body .board{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px}
.arch-body .beat{padding:0;overflow:hidden}.arch-body .beat header{display:flex;gap:8px;align-items:center;padding:8px 10px}.arch-body .beat header em{font-style:normal;font-weight:800;color:#0d0f12;border-radius:6px;width:30px;height:30px;display:grid;place-items:center;flex:none;font-size:12px}.arch-body .beat h3{margin:0;font-size:15px}.arch-body .beat small{color:var(--mute)}
.arch-body .pair{display:grid;grid-template-columns:repeat(3,1fr);gap:2px;background:#000}.arch-body .pair figure,.arch-body .pair>div{margin:0;aspect-ratio:16/9;overflow:hidden;position:relative}.arch-body .pair img{width:100%;height:100%;object-fit:cover}
.arch-body .ph{position:absolute;inset:0;display:flex;flex-direction:column;gap:4px;padding:8px;background:var(--chip);font-size:10px;color:var(--mute);overflow:hidden}.arch-body .ph b{color:var(--ink)}
.arch-body dl{display:grid;grid-template-columns:20px 1fr;gap:2px 6px;margin:8px 10px;font-size:12px}.arch-body dd{margin:0;color:var(--mute)}
.arch-body .refs{display:flex;gap:4px;align-items:center;padding:0 10px 10px}.arch-body .refs span{font-size:10px;color:var(--mute);text-transform:uppercase}.arch-body .refs img{height:34px;border-radius:4px}
.arch-body .hlgrid{display:grid;gap:12px}.arch-body .hlgrid figure{margin:0}.arch-body .hlgrid figcaption{color:var(--mute);font-size:12px;margin-top:4px}
.arch-body .strip{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;border-radius:6px;overflow:hidden}.arch-body .strip img{aspect-ratio:16/9;object-fit:cover;width:100%}
.arch-body .sw{display:flex;gap:4px;margin:8px 0}.arch-body .sw i{flex:1;height:22px;border-radius:4px}
.arch-body .rules{display:grid;grid-template-columns:auto 1fr;gap:3px 8px;font-size:12.5px}.arch-body .rules b{color:var(--mute)}
.arch-body .tiles2,.arch-body .order,.arch-body .flow{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}
.arch-body .tiles2 div,.arch-body .flow div{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:6px 10px;font-size:12px}
.arch-body .sbar{position:relative;height:36px;background:var(--card);border-radius:8px;border:1px solid var(--line)}.arch-body .slot{position:absolute;top:5px;bottom:5px;background:var(--teal);color:#fff;border-radius:5px;display:grid;place-items:center;font-weight:700;font-size:11px;text-decoration:none}.arch-body .nohl{position:absolute;top:0;bottom:0;background:var(--chip);color:var(--mute);font-size:10px;display:grid;place-items:center;overflow:hidden}
.arch-body .spv,.arch-body .subs,.arch-body .phs,.arch-body .night,.arch-body .found{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin:10px 0}
.arch-body .fr,.arch-body .sth{position:relative;border-radius:8px;overflow:hidden}.arch-body .fr img,.arch-body .sth img{width:100%;aspect-ratio:16/9;object-fit:cover}
.arch-body .fr figcaption,.arch-body .sth .cap{position:absolute;left:6px;right:6px;bottom:6px;text-align:center;font-size:12px;color:#fff;text-shadow:0 1px 4px #000}
.arch-body .curve{width:100%;height:auto;display:block;background:#161a1f;border-radius:6px}.arch-body .curve .bl{fill:#9aa4b2;font-size:11px}.arch-body .curve .hl2{fill:#e8e6e1;font-size:10px;text-anchor:middle}
.arch-body .mx{display:grid;gap:3px;align-items:center;font-size:11px;overflow-x:auto;padding-bottom:6px}.arch-body .mx i{display:block;border-radius:50%;margin:auto;background:var(--chip)}.arch-body .mx .d0{width:4px;height:4px}.arch-body .mx .d1{width:8px;height:8px;background:#2fbfa5}.arch-body .mx .d2{width:13px;height:13px;background:#d6a243}.arch-body .mx .d3{width:18px;height:18px;background:#e05a47}
.arch-body .sw2{overflow-x:auto;max-width:100%;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px}.arch-body .swin{position:relative;min-width:640px;padding-bottom:20px}.arch-body .swh,.arch-body .swr{display:grid;grid-template-columns:110px 1fr;gap:8px;min-width:640px}.arch-body .hrs,.arch-body .trk{position:relative;height:26px}.arch-body .hrs b{position:absolute;font-size:10px;color:var(--mute)}.arch-body .trk{background:var(--chip);border-radius:5px}.arch-body .rb{position:absolute;top:2px;bottom:2px;border-radius:4px;font-size:10px;font-weight:700;display:flex;align-items:center;padding:0 5px;white-space:nowrap;overflow:hidden;color:#0d0f12;background:#2fbfa5}.arch-body .gl{position:absolute;left:118px;right:0;top:20px;bottom:0;pointer-events:none}.arch-body .gl div{position:absolute;top:0;bottom:0;border-left:1px dashed #e05a47}.arch-body .gl em{position:absolute;bottom:-2px;left:3px;font-size:9px;color:var(--mute);font-style:normal}
.arch-body table{width:100%;border-collapse:collapse;font-size:12.5px;margin-top:8px}.arch-body th,.arch-body td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left}
.arch-body .cmd{background:var(--chip);border:1px solid var(--line);border-radius:8px;padding:10px;font-size:12px;white-space:pre-wrap;overflow-x:auto}
.arch-body .found span{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--teal);border-radius:6px;padding:6px 8px;font-size:12px}
"""


def main() -> int:
    src = SITE_HTML.read_text(encoding="utf-8")
    existing_imgs = {p.name for p in SITE_IMG.iterdir() if p.is_file()}
    ARCH_IMG.mkdir(parents=True, exist_ok=True)
    copied: set[str] = set()

    blocks = []
    for sec_id, label in SECTIONS:
        m = re.search(rf'<section id="{sec_id}">(.*?)</section>', src, re.S)
        if not m:
            raise RuntimeError(f"Missing section #{sec_id} in site/index.html")
        body = m.group(1)

        # Prefix internal ids and anchors so they never collide with v8 ids
        body = re.sub(r'\bid="([^"]+)"', r'id="arch-\1"', body)
        body = re.sub(r'\bhref="#([^"]+)"', r'href="#arch-\1"', body)

        # Remove <img class="ov" ...> when target image does not exist in site/img/
        def handle_img(match: re.Match) -> str:
            tag = match.group(0)
            sm = re.search(r'src="img/([^"]+)"', tag)
            if not sm:
                return tag
            fname = sm.group(1)
            if fname in existing_imgs:
                copied.add(fname)
                tag = tag.replace(f'src="img/{fname}"', f'src="archive/img/{fname}"')
                tag = re.sub(r'\s+onerror="[^"]*"', "", tag)
                if "loading=" not in tag:
                    tag = tag.replace("<img ", '<img loading="lazy" ', 1)
                return tag
            # Fallback image if onerror pointed to an existing fallback
            fb = re.search(r"onerror=\"this\.src='img/([^']+)'\"", tag)
            if fb and fb.group(1) in existing_imgs:
                fb_name = fb.group(1)
                copied.add(fb_name)
                tag = re.sub(r'src="img/[^"]+"', f'src="archive/img/{fb_name}"', tag)
                tag = re.sub(r'\s+onerror="[^"]*"', "", tag)
                if "loading=" not in tag:
                    tag = tag.replace("<img ", '<img loading="lazy" ', 1)
                return tag
            # Otherwise remove missing overlay img so the .ph placeholder shows cleanly with zero 404s
            return ""

        body = re.sub(r"<img\b[^>]*>", handle_img, body)
        # Collapse multi-line inner blocks cleanly to keep file well under 1000 lines
        body_compact = re.sub(r"\n\s*", " ", body).strip()
        blocks.append(
            f'  <details class="arch-sec">\n'
            f'    <summary>{label}</summary>\n'
            f'    <div class="arch-body">{body_compact}</div>\n'
            f'  </details>'
        )

    for fname in sorted(copied):
        shutil.copy2(SITE_IMG / fname, ARCH_IMG / fname)

    archive_html = (
        '<details class="archive">\n'
        '  <summary>Lưu trữ · bản storyboard cũ (v1–v7, đã thay thế)</summary>\n'
        '  <p class="arch-note">Bản cũ (v4/v1–v7) bị thay thế vì thứ tự đặt Cổng Tam Giới trước Tộc Rùa làm sai đạo cụ mai rùa, thiếu Linh ở b01/b09a/b09b, và cảnh kết xếp hàng ngang kiểu dàn đội hình thay vì áp-phích tỏa tâm.</p>\n'
        + "\n".join(blocks)
        + "\n</details>\n"
    )

    v8 = V8_HTML.read_text(encoding="utf-8")
    # Remove any prior archive injection for idempotence
    v8 = re.sub(r"/\* Archived old storyboard.*?(?=</style>)", "", v8, flags=re.S)
    v8 = re.sub(r'<details class="archive">.*?</details>\s*(?=<footer>)', "", v8, flags=re.S)

    assert "</style>" in v8 and "<footer>" in v8
    v8 = v8.replace("</style>", ARCH_CSS + "\n</style>", 1)
    v8 = v8.replace("<footer>", archive_html + "\n<footer>", 1)
    V8_HTML.write_text(v8, encoding="utf-8")
    lines = len(v8.splitlines())
    print(f"OK v8/index.html updated ({lines} lines), copied {len(copied)} images to v8/archive/img/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
