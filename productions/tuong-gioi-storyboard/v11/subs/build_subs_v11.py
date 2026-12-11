"""Build v11 subs outputs from agy_raw.json (agy-written Vietnamese verse).

Lane job only (brief v11poem): check prosody, build POEMS.md / subs.json / SRTs / NOTES.md.
Prosody analyzer adapted from v8/prod/subs/build_subs.py (strip_tone/extract_rime/tokenize).
Brief check per couplet: 6/8 syllables, vần lưng (rime of syll6 of 6-line == rime of syll6 of
8-line), each vi line <= 42 chars. Tone pattern (v8 A rule 3) and liên hoàn reported separately.
"""
from __future__ import annotations
import json, re, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
V = HERE.parent
BEATS = json.loads((V / "beats-v11.json").read_text(encoding="utf-8"))
RAW = json.loads((HERE / "agy_raw.json").read_text(encoding="utf-8"))

TONE_MAP = {"\u0300": "huyền", "\u0301": "sắc", "\u0309": "hỏi", "\u0303": "ngã", "\u0323": "nặng"}
VOWELS = set("aeiouyăâêôơư")

def strip_tone(word: str) -> tuple[str, str]:
    nfd = unicodedata.normalize("NFD", word.lower())
    tone, kept = "ngang", []
    for ch in nfd:
        if ch in TONE_MAP:
            tone = TONE_MAP[ch]
        else:
            kept.append(ch)
    return unicodedata.normalize("NFC", "".join(kept)), tone

def tone_class(tone: str) -> str:
    return "B" if tone in ("ngang", "huyền") else "T"

def extract_rime(word: str) -> str:
    base, _ = strip_tone(word)
    base = re.sub(r"[^a-zà-ỹăâêôơưđ]", "", base)
    if base.startswith("qu") and len(base) > 2:
        rest = base[2:]
        if rest in ("y", "i"):
            return "uy"
        if rest.startswith(("y", "i")):
            return "u" + rest
        return "o" + rest if rest[0] in ("a", "e", "ă") else "u" + rest
    if base.startswith("gi"):
        if base in ("gi", "gin", "gip", "git"):
            return "i" + base[2:]
        if len(base) > 2 and base[2] in VOWELS:
            if base.startswith("giê"):
                return "iê" + base[3:]
            return base[2:]
        return "i" + base[2:]
    i = 0
    while i < len(base) and base[i] not in VOWELS:
        i += 1
    rime = base[i:]
    if rime == "y":
        rime = "i"
    return rime

def tokenize(line: str) -> list[str]:
    cleaned = re.sub(r"[,\.\?!:;\"“”‘’—–\-\(\)…]", " ", line)
    return [w for w in cleaned.split() if w]

def analyze(line: str) -> list[dict]:
    out = []
    for w in tokenize(line):
        base, tone = strip_tone(w)
        out.append({"word": w, "base": base, "tone": tone, "bt": tone_class(tone), "rime": extract_rime(w)})
    return out

def tone_rule6(a: list[dict]) -> bool:
    return len(a) == 6 and a[1]["bt"] == "B" and a[3]["bt"] == "T" and a[5]["bt"] == "B"

def tone_rule8(a: list[dict]) -> bool:
    return (len(a) == 8 and a[1]["bt"] == "B" and a[3]["bt"] == "T" and a[5]["bt"] == "B"
            and a[7]["bt"] == "B" and {a[5]["tone"], a[7]["tone"]} == {"ngang", "huyền"})

def couplet_check(vi6: str, vi8: str) -> dict:
    a6, a8 = analyze(vi6), analyze(vi8)
    ok_count = len(a6) == 6 and len(a8) == 8
    r6 = a6[5]["rime"] if len(a6) == 6 else None
    r8 = a8[5]["rime"] if len(a8) == 8 else None
    ok_rhyme = r6 is not None and r6 == r8
    ok_len = len(vi6) <= 42 and len(vi8) <= 42
    return {
        "a6": a6, "a8": a8, "n6": len(a6), "n8": len(a8),
        "w6": a6[5]["word"] if len(a6) == 6 else "-", "w8": a8[5]["word"] if len(a8) == 8 else "-",
        "r6": r6, "r8": r8, "ok_count": ok_count, "ok_rhyme": ok_rhyme, "ok_len": ok_len,
        "tone_ok": tone_rule6(a6) and tone_rule8(a8),
        "fail": not (ok_count and ok_rhyme and ok_len),
    }

def ts(sec: float) -> str:
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

beats = BEATS["beats"]
raw_by_id = {c["beat"]: c for c in RAW["couplets"]}
assert [b["id"] for b in beats] == [c["beat"] for c in RAW["couplets"]], "beat order mismatch agy_raw vs beats-v11"

rows, slots = [], []
prev_rime8 = None
for b in beats:
    c = raw_by_id[b["id"]]
    chk = couplet_check(c["vi6"], c["vi8"])
    # liên hoàn (informational): rime of syll8 here vs syll6 rime of next couplet — filled below
    lien = None
    rows.append({"beat": b, "c": c, "chk": chk, "lien_prev_rime8": prev_rime8})
    prev_rime8 = chk["a8"][7]["rime"] if chk["n8"] == 8 else None

for i, r in enumerate(rows):
    # liên hoàn from previous couplet's syll8 to this couplet's syll6
    if i == 0:
        r["lien"] = "n/a (first)"
    else:
        prev = rows[i-1]["chk"]
        r["lien"] = "PASS" if (prev["n8"] == 8 and r["chk"]["n6"] == 6 and prev["a8"][7]["rime"] == r["chk"]["a6"][5]["rime"]) else "break"

lull = RAW["lullaby"]
lull_rows = []
lull_fail = False
# lullaby = two couplets (lines 1-2, 3-4)
for j in (0, 2):
    chk = couplet_check(lull["vi"][j], lull["vi"][j+1])
    lull_rows.append((j+1, chk))
    lull_fail = lull_fail or chk["fail"]
starts_aoi = lull["vi"][0].startswith("À ơi")
if not starts_aoi or len(lull["vi"]) != 4:
    lull_fail = True

fails = [r for r in rows if r["chk"]["fail"]]
tone_exceptions = [r["beat"]["id"] for r in rows if not r["chk"]["tone_ok"]]
lien_breaks = [r["beat"]["id"] for r in rows if r["lien"] == "break"]
k = len(fails)

for r in rows:
    b, c, chk = r["beat"], r["c"], r["chk"]
    start, end = float(b["start"]), float(b["start"]) + float(b["dur"])
    slots.append({
        "id": b["id"], "beat": b["id"], "start": start, "end": end, "dur": float(b["dur"]),
        "title_vi": b["title_vi"],
        "vi": f"{c['vi6']}\n{c['vi8']}", "vi_lines": [c["vi6"], c["vi8"]],
        "en": c["en"].replace("\n", " "),
        "vi_chars": [len(c["vi6"]), len(c["vi8"])],
        "syllables": [chk["n6"], chk["n8"]],
        "cps_vi": round((len(c["vi6"]) + 1 + len(c["vi8"])) / (end - start), 2),
        "prosody_fail": chk["fail"],
        "is_verse_card": b["id"] == "b13",
    })

b13 = raw_by_id["b13"]
subs = {
    "version": "v11",
    "title": BEATS.get("title", "Tưởng Giới – Đứa Con Trở Về"),
    "han_nom": BEATS.get("han_nom", "想界"),
    "source_beats": "../beats-v11.json",
    "source_text": "agy_raw.json — Vietnamese verse written by agy (headless), see agy_prompt.txt / run_agy.py",
    "lullaby": {
        "beats": ["b01", "b13"],
        "vi_lines": lull["vi"], "en_lines": lull.get("en", []),
        "note": "Bà's voice (hát ru): clean at b01, clear again alone under the verse card at b13 — beats-v11.json lullaby.states.",
    },
    "verse_card_text": {"beat": "b13", "vi_lines": [b13["vi6"], b13["vi8"]], "en": b13["en"], "title_vi": "Thẻ thơ + 想界"},
    "slots": slots,
}
(HERE / "subs.json").write_text(json.dumps(subs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def write_srt(path: Path, key_lines):
    out = []
    for i, (s, text) in enumerate(key_lines, 1):
        out.append(f"{i}\n{ts(s['start'])} --> {ts(s['end'])}\n{text}\n")
    path.write_text("\n".join(out), encoding="utf-8")

write_srt(HERE / "subs-vi.srt", [(s, s["vi"]) for s in slots])
write_srt(HERE / "subs-en.srt", [(s, s["en"]) for s in slots])

# POEMS.md
p = []
p.append("# Tưởng Giới v11 — Phụ đề lục bát + hát ru À ơi (90 s, 14 nhịp)")
p.append("")
p.append("Phụ đề thơ lục bát (mỗi nhịp một cặp 6–8, tối đa 2 dòng trên màn hình, mỗi dòng ≤ 42 ký tự), "
         "định giờ theo `beats-v11.json` (b01 0.0 s … b13 83.0–90.0 s). "
         "Chữ tiếng Việt do **agy** viết (giữ nguyên ở `agy_raw.json`; prompt ở `agy_prompt.txt`, chạy bằng `run_agy.py`); lane này chỉ kiểm thi luật và dựng `subs.json` + SRT.")
p.append("")
p.append("## Hát ru của bà (b01 và b13)")
p.append("")
p.append(f"- VI: " + " / ".join(f"“{x}”" for x in lull["vi"]))
p.append(f"- EN: " + " / ".join(f"“{x}”" for x in lull.get("en", [])))
p.append("- Giọng bà: sạch ở b01, trong veo trở lại một mình dưới thẻ thơ ở b13 (vỡ reverbed ở b02, muffled dưới trận chiến, tắt ở mắt Kim Quy b12 — xem `beats-v11.json` → `lullaby.states`).")
p.append("")
p.append("## 14 cặp lục bát theo nhịp")
p.append("")
p.append("| Nhịp | Mốc | Tiêu đề | Tiếng Việt (6 / 8) | English |")
p.append("|---|---|---|---|---|")
for s in slots:
    vi = "<br>".join(s["vi_lines"])
    p.append(f"| `{s['id']}` | {s['start']:.0f}–{s['end']:.0f}s | {s['title_vi']} | {vi} | {s['en']} |")
p.append("")
p.append("## Thẻ thơ kết (b13)")
p.append("")
p.append(f"Thẻ đen `{b13['vi6']} {b13['vi8']}` dưới đại tự **想界 — Tưởng Giới: Đứa Con Trở Về**; "
         "cặp b13 trong bảng trên chính là verse-card text (`subs.json` → `verse_card_text`), xuất hiện trọn 83.0–90.0 s cùng lời ru trong veo.")
p.append("")
p.append(f"Thi luật (kiểm bằng `build_subs_v11.py`): số tiếng 6/8 + vần lưng (tiếng 6 câu 6 ↔ tiếng 6 câu 8) + ≤42 ký tự/dòng — "
         f"đạt {14-k}/14 cặp, hỏng {k}. Bảng chi tiết trong `NOTES.md`.")
p.append("")
(HERE / "POEMS.md").write_text("\n".join(p), encoding="utf-8")

# NOTES.md — summary first (<=10 lines), then prosody table
defect_bits = []
if k:
    defect_bits.append("prosody FAIL at: " + ", ".join(r["beat"]["id"] for r in fails))
else:
    defect_bits.append("no brief-prosody fails (6/8 + vần lưng + ≤42 chars all pass)")
if tone_exceptions:
    defect_bits.append("v8-A tone-rule exceptions at: " + ", ".join(tone_exceptions))
if lien_breaks:
    defect_bits.append(f"liên hoàn (informational, not in brief check) breaks into: {', '.join(lien_breaks)}")
if lull_fail:
    defect_bits.append("lullaby prosody/start FAIL — see table")

n = []
n.append("# v11poem NOTES — lục bát subs + À ơi lullaby")
n.append(f"Outcome: 14 couplets (b01–b13 incl. b11r) + 4-line hát ru lullaby written by agy; POEMS.md/subs.json/subs-vi.srt/subs-en.srt built from beats-v11.json timing.")
n.append("Credits: 0 cr before → 0 cr after (agy lane; no Flow/browser spend, no Helium tab opened).")
n.append("Files: V/subs/{POEMS.md, subs.json, subs-vi.srt, subs-en.srt, NOTES.md}; kept inputs {agy_prompt.txt, run_agy.py, agy_raw.json, agy_run.log, build_subs_v11.py}.")
n.append(f"Prosody fails (brief check: 6/8 syllables + vần lưng + ≤42 chars/row): {k}/14 couplets" + (f" — FAIL: {', '.join(r['beat']['id'] for r in fails)}" if k else " — all pass") + f"; lullaby {'FAIL' if lull_fail else 'pass'}.")
n.append("Defects: " + "; ".join(defect_bits) + ".")
n.append("Re-asks to agy: 0 (first agy output passed the brief check; tone rule/liên hoàn reported in table below are informational only)." if k == 0 else "Re-asks: see table; if k>0 a single re-ask with failing lines is required by the brief before sign-off.")
n.append("Timing: slots use beats-v11.json start/dur verbatim (0.0–90.0 s, 14 cues); b13 slot = verse-card text under 想界.")
n.append("")
n.append("## Prosody table (brief check = Count + Vần lưng + ≤42; Tone = v8 Phương án A rule 3; Liên hoàn = syll8→next syll6, informational)")
n.append("")
n.append("| Beat | Mốc | Câu 6 (tiếng/ký tự) | Câu 8 (tiếng/ký tự) | Vần lưng: tiếng 6 (câu 6) ↔ tiếng 6 (câu 8) | Count | Vần lưng | ≤42 | Tone (v8 A) | Liên hoàn vào | Kết |")
n.append("|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    b, c, chk = r["beat"], r["c"], r["chk"]
    res = "FAIL" if chk["fail"] else "OK"
    n.append(f"| `{b['id']}` | {b['start']:.0f}–{b['start']+b['dur']:.0f}s | {c['vi6']} ({chk['n6']}/{len(c['vi6'])}) | "
             f"{c['vi8']} ({chk['n8']}/{len(c['vi8'])}) | {chk['w6']} (-{chk['r6']}) ↔ {chk['w8']} (-{chk['r8']}) | "
             f"{'OK' if chk['ok_count'] else 'FAIL'} | {'OK' if chk['ok_rhyme'] else 'FAIL'} | {'OK' if chk['ok_len'] else 'FAIL'} | "
             f"{'OK' if chk['tone_ok'] else 'EXC'} | {r['lien']} | {res} |")
n.append("")
n.append("## Lullaby check (4 lines, 6-8-6-8, starts “À ơi”)")
n.append("")
n.append("| Dòng | Câu | Tiếng/ký tự | Vần lưng | Tone |")
n.append("|---|---|---|---|---|")
for idx, chk in lull_rows:
    n.append(f"| {idx}–{idx+1} | {lull['vi'][idx-1]} / {lull['vi'][idx]} | "
             f"{chk['n6']}/{len(lull['vi'][idx-1])} · {chk['n8']}/{len(lull['vi'][idx])} | "
             f"{chk['w6']} (-{chk['r6']}) ↔ {chk['w8']} (-{chk['r8']}) {'OK' if chk['ok_rhyme'] else 'FAIL'} | {'OK' if chk['tone_ok'] else 'EXC'} |")
n.append(f"| Start “À ơi”: {'OK' if starts_aoi else 'FAIL'} | Beats b01 + b13 | EN lines: {len(lull.get('en', []))} | | |")
n.append("")
n.append("## Method")
n.append("- agy headless exactly as `subtitles/run_subs.py`: `agy -p <agy_prompt.txt> --dangerously-skip-permissions --print-timeout 900s`, cwd = this folder; output `agy_raw.json` + log `agy_run.log`. No 429/cap encountered.")
n.append("- Lane built only: checker/builder `build_subs_v11.py` (analyzer adapted from v8 `prod/subs/build_subs.py`) → `subs.json`, `subs-vi.srt`, `subs-en.srt`, `POEMS.md`, this NOTES.md.")
n.append("- EN lines are agy's own translations carried in `agy_raw.json` (single line per beat, ≤80 chars target in prompt).")
n.append("")
(HERE / "NOTES.md").write_text("\n".join(n), encoding="utf-8")

print(f"couplets=14 fail={k} fails={[r['beat']['id'] for r in fails]} tone_exceptions={tone_exceptions} lien_breaks={lien_breaks} lullaby_fail={lull_fail} starts_aoi={starts_aoi}")
for r in rows:
    chk = r["chk"]
    print(r["beat"]["id"], chk["n6"], chk["n8"], len(r["c"]["vi6"]), len(r["c"]["vi8"]), chk["w6"], chk["r6"], "/", chk["w8"], chk["r8"], "tone_ok=", chk["tone_ok"], "lien=", r["lien"], "FAIL" if chk["fail"] else "OK")
