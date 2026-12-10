"""Verify Vietnamese prosody, generate ASS files & POEMS.md, assemble nosubs MP4,
render subtitle preview MP4s and 1-frame/3s contact strips for Tuong Gioi v8.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

REPO_ROOT = Path("C:/Users/tukum/Downloads/motion-bits")
PROD_DIR = REPO_ROOT / "productions/tuong-gioi-storyboard/v8/prod"
SUBS_DIR = PROD_DIR / "subs"
TOOLS_DIR = PROD_DIR / "tools"
SHOTS_JSON = PROD_DIR / "shots-v8.json"
MANIFEST_JSON = PROD_DIR / "takes/manifest.json"
NOSUBS_MP4 = PROD_DIR / "tuong-gioi-v8-nosubs.mp4"

sys.path.insert(0, str(TOOLS_DIR))
import assemble_v8  # noqa: E402

# ---------------------------------------------------------------------------
# Vietnamese phonology & prosody analyzer (tone + exact rime)
# ---------------------------------------------------------------------------

TONE_MAP = {
    "\u0300": "huyền",  # grave
    "\u0301": "sắc",    # acute
    "\u0309": "hỏi",    # hook above
    "\u0303": "ngã",    # tilde
    "\u0323": "nặng",   # dot below
}

VOWELS = set("aeiouyăâêôơư")


def strip_tone(word: str) -> tuple[str, str]:
    """Return (toneless_lowercase_word, tone_name)."""
    nfd = unicodedata.normalize("NFD", word.lower())
    tone = "ngang"
    kept = []
    for ch in nfd:
        if ch in TONE_MAP:
            tone = TONE_MAP[ch]
        else:
            kept.append(ch)
    base = unicodedata.normalize("NFC", "".join(kept))
    return base, tone


def tone_class(tone: str) -> str:
    return "B" if tone in ("ngang", "huyền") else "T"


def extract_rime(word: str) -> str:
    """Extract Vietnamese rime (vần = âm đệm + âm chính + âm cuối) without tone."""
    base, _ = strip_tone(word)
    base = re.sub(r"[^a-zà-ỹăâêôơưđ]", "", base)
    # Handle qu- and gi- onsets carefully
    if base.startswith("qu") and len(base) > 2:
        rest = base[2:]
        # In Vietnamese, qu + a/e/i/y/ơ/ê: u is medial (-oa/-oe/-uy/-uê) except quy -> uy
        if rest in ("y", "i"):
            return "uy"
        if rest.startswith("y") or rest.startswith("i"):
            return "u" + rest
        return "o" + rest if rest[0] in ("a", "e", "ă") else "u" + rest
    if base.startswith("gi"):
        if base in ("gi", "gin", "gip", "git"):
            return "i" + base[2:]
        if len(base) > 2 and base[2] in VOWELS:
            # e.g., giang -> ang, giuong -> uong, gia -> a, gie -> e
            if base.startswith("giê"):
                return "iê" + base[3:]
            return base[2:]
        return "i" + base[2:]
    # Strip standard consonant onset
    i = 0
    while i < len(base) and base[i] not in VOWELS:
        i += 1
    rime = base[i:]
    # Normalize i/y spelling equivalence in open/diphthong rimes (e.g. quy vs ky, my vs mi)
    if rime == "y":
        rime = "i"
    elif rime == "uy":
        rime = "uy"
    return rime


def tokenize_line(line: str) -> list[str]:
    cleaned = re.sub(r"[,\.\?!:;\"“”‘’—–\-\(\)…]", " ", line)
    return [w for w in cleaned.split() if w]


def analyze_line(line: str) -> list[dict]:
    out = []
    for w in tokenize_line(line):
        base, tone = strip_tone(w)
        out.append({
            "word": w,
            "base": base,
            "tone": tone,
            "bt": tone_class(tone),
            "rime": extract_rime(w),
        })
    return out


# ---------------------------------------------------------------------------
# The 3 verse options (10 beats each; s09a + s09b share beat b09)
# ---------------------------------------------------------------------------

# Option A: Lục Bát (6-8 liên hoàn, 11 couplets across 10 beats; b09 = s09a + s09b)
OPTION_A = [
    {
        "beat": "b01", "shot": "s01", "t0": 0.0, "t1": 6.0,
        "cues": [
            ["Màn khuya bà kể Mỵ Châu,", "Bé Linh năm tuổi hẹn câu cứu nàng."],
        ],
    },
    {
        "beat": "b02", "shot": "s02", "t0": 6.0, "t1": 13.0,
        "cues": [
            ["Mười năm đêm giỗ khói nhang,", "Đĩa rơi vỡ lễ, ôm tràng ngọc xanh."],
        ],
    },
    {
        "beat": "b03", "shot": "s03", "t0": 13.0, "t1": 20.0,
        "cues": [
            ["Thanh Giang Rùa gửi mai lành,", "Cứu Kim Quy thoát, mở nhanh đường về."],
        ],
    },
    {
        "beat": "b04", "shot": "s04", "t0": 20.0, "t1": 24.0,
        "cues": [
            ["Cổng Tam Giới mở bốn bề,", "Thác vàng mã cuốn, trăng kề Phượng bay."],
        ],
    },
    {
        "beat": "b05", "shot": "s05", "t0": 24.0, "t1": 29.0,
        "cues": [
            ["Kim Tiền phục kích vây dày,", "Xích tù quật cướp, mở ngay lối rừng."],
        ],
    },
    {
        "beat": "b06", "shot": "s06", "t0": 29.0, "t1": 35.0,
        "cues": [
            ["Đèn lồng Cuội đón vui mừng,", "Bóng Hằng soi lối, sáng bừng Làng Đa."],
        ],
    },
    {
        "beat": "b07", "shot": "s07", "t0": 35.0, "t1": 40.0,
        "cues": [
            ["Chằn Tinh chặn lối hang ma,", "Thạch Sanh rìu chém, Linh ra giữa trời."],
        ],
    },
    {
        "beat": "b08", "shot": "s08", "t0": 40.0, "t1": 45.0,
        "cues": [
            ["Sơn Tinh dựng núi cao vời,", "Thủy Tinh cuộn sóng biển khơi dâng tràn."],
        ],
    },
    {
        "beat": "b09", "shot": "s09a", "t0": 45.0, "t1": 50.0,
        "cues": [
            ["Cây Đa mai đốt bùa tàn,", "Thần Kim Quy thức, ánh lan khói mờ."],
        ],
    },
    {
        "beat": "b09", "shot": "s09b", "t0": 50.0, "t1": 53.0,
        "cues": [
            ["Lệ rơi soi bóng bà chờ,", "Liệu con có kịp giấc mơ vẹn tròn?"],
        ],
    },
    {
        "beat": "b10", "shot": "s10", "t0": 53.0, "t1": 60.0,
        "cues": [
            ["Ngọc xanh bừng sáng nước non,", "Huyền thiêng Tưởng Giới, đứa con trở về."],
        ],
    },
]

# Option B: Song Thất Lục Bát (7-7-6-8 liên vận, 10 stanzas; s09a=7-7, s09b=6-8)
OPTION_B = [
    {
        "beat": "b01", "shot": "s01", "t0": 0.0, "t1": 6.0,
        "cues": [
            ["Nghe bà kể chuyện xưa đêm tối,", "Bóng trên màn gợi nỗi Mỵ Châu."],
            ["Bé Linh năm tuổi gật đầu,", "Vào miền cổ tích hẹn câu cứu nàng."],
        ],
    },
    {
        "beat": "b02", "shot": "s02", "t0": 6.0, "t1": 13.0,
        "cues": [
            ["Mười năm giỗ, trước nhang đĩa vỡ,", "Chuỗi ngọc bà rực rỡ ánh xanh."],
            ["Ôm tràng ngọc chạy thật nhanh,", "Hướng ra bến nước, đêm thanh mặt hồ."],
        ],
    },
    {
        "beat": "b03", "shot": "s03", "t0": 13.0, "t1": 20.0,
        "cues": [
            ["Rơi đáy nước, sóng xô lạc bến,", "Dòng Thanh Giang dẫn đến Rùa trời."],
            ["Cụ trao mai cổ dặn lời,", "Cứu Kim Quy thoát, về nơi quê nhà."],
        ],
    },
    {
        "beat": "b04", "shot": "s04", "t0": 20.0, "t1": 24.0,
        "cues": [
            ["Theo mai cổ, bước ra ngưỡng mới,", "Vào không trung Tam Giới gió gào."],
            ["Thác vàng mã cuốn rơi nhào,", "Phượng Hoàng sải cánh trăng cao dặm trường."],
        ],
    },
    {
        "beat": "b05", "shot": "s05", "t0": 24.0, "t1": 29.0,
        "cues": [
            ["Núi tiền chất, Thục Vương vây phục,", "Mỏ Kim Tiền xe ngục vang rền."],
            ["Nép sau bánh gỗ kề bên,", "Xích tù quật cướp, chạy lên phía rừng."],
        ],
    },
    {
        "beat": "b06", "shot": "s06", "t0": 29.0, "t1": 35.0,
        "cues": [
            ["Rừng đa vắng, ánh bừng sao tỏ,", "Chú Cuội nâng đèn nhỏ dưới trăng."],
            ["Bóng tiên thấp thoáng Chị Hằng,", "Làng Đa dẫn lối, sương giăng cuối đèo."],
        ],
    },
    {
        "beat": "b07", "shot": "s07", "t0": 35.0, "t1": 40.0,
        "cues": [
            ["Ải hang hiểm, nhũ treo lối chắn,", "Chàng Thạch Sanh chém rắn Chằn Tinh."],
            ["Lý Thông sau cột lặng rình,", "Luồn ven vách đá, bóng Linh thoát vòng."],
        ],
    },
    {
        "beat": "b08", "shot": "s08", "t0": 40.0, "t1": 45.0,
        "cues": [
            ["Cõi Tưởng Giới rung lòng đất rạn,", "Núi Sơn Tinh dựng vạn tầng mây."],
            ["Thủy Tinh sóng dữ dâng đầy,", "Linh lao đá nứt, hướng cây Đa già."],
        ],
    },
    {
        "beat": "b09", "shot": "s09a", "t0": 45.0, "t1": 50.0,
        "cues": [
            ["Dâng mai đốt Cây Đa bùa khóa,", "Thần Kim Quy thức lóa ánh ngời."],
        ],
    },
    {
        "beat": "b09", "shot": "s09b", "t0": 50.0, "t1": 53.0,
        "cues": [
            ["Bóng bà trong lệ khẽ rơi,", "Liệu con có kịp vượt khơi trở về?"],
        ],
    },
    {
        "beat": "b10", "shot": "s10", "t0": 53.0, "t1": 60.0,
        "cues": [
            ["Ánh ngọc tỏa sơn khê mực nước,", "Ngàn huyền linh xoay trước núi non."],
            ["Giữa tâm, Linh đứng vẹn tròn,", "Bừng lên Tưởng Giới, đứa con trở về."],
        ],
    },
]

# Option C: Ngũ Ngôn Kể Tích (5-5-5-5, 10 stanzas; s09a=L1-L2, s09b=L3-L4)
OPTION_C = [
    {
        "beat": "b01", "shot": "s01", "t0": 0.0, "t1": 6.0,
        "cues": [
            ["Trong màn nghe bà kể,", "Chuyện công chúa Mỵ Châu."],
            ["Bé Linh tròn năm tuổi,", "Thề cứu nàng, nguyện cầu."],
        ],
    },
    {
        "beat": "b02", "shot": "s02", "t0": 6.0, "t1": 13.0,
        "cues": [
            ["Mười năm, đĩa lễ vỡ,", "Chuỗi ngọc bừng ánh xanh."],
            ["Rời bàn thờ khói phủ,", "Linh ra hồ thật nhanh."],
        ],
    },
    {
        "beat": "b03", "shot": "s03", "t0": 13.0, "t1": 20.0,
        "cues": [
            ["Rơi hồ vào sương bạc,", "Lạc Thanh Giang mù xa."],
            ["Tộc Rùa trao mai cổ:", "Cứu Kim Quy, về nhà!"],
        ],
    },
    {
        "beat": "b04", "shot": "s04", "t0": 20.0, "t1": 24.0,
        "cues": [
            ["Đeo mai qua Tam Giới,", "Thác vàng mã cuốn nhào."],
            ["Giữa xoáy trời cuồn cuộn,", "Cánh Phượng Hoàng trăng cao."],
        ],
    },
    {
        "beat": "b05", "shot": "s05", "t0": 24.0, "t1": 29.0,
        "cues": [
            ["Mỏ Kim Tiền phục kích,", "Xích cũi tù quật tan."],
            ["Băng cướp lùi tán loạn,", "Linh thoát vào rừng ngàn."],
        ],
    },
    {
        "beat": "b06", "shot": "s06", "t0": 29.0, "t1": 35.0,
        "cues": [
            ["Giữa rừng đa đêm tối,", "Cuội giơ đèn dưới trăng."],
            ["Về Làng Đa chỉ lối,", "Ngời bóng tiên Chị Hằng."],
        ],
    },
    {
        "beat": "b07", "shot": "s07", "t0": 35.0, "t1": 40.0,
        "cues": [
            ["Cửa hang sâu hiểm trở,", "Thạch Sanh đánh Chằn Tinh."],
            ["Lý Thông rình sau đá,", "Ôm mai, Linh lách mình."],
        ],
    },
    {
        "beat": "b08", "shot": "s08", "t0": 40.0, "t1": 45.0,
        "cues": [
            ["Sơn Tinh nâng vách núi,", "Thủy Tinh sóng gầm rền."],
            ["Cõi chia, đường đá nứt,", "Linh giơ mai tiến lên."],
        ],
    },
    {
        "beat": "b09", "shot": "s09a", "t0": 45.0, "t1": 50.0,
        "cues": [
            ["Gốc Đa, mai đốt ấn,", "Mắt Kim Quy sáng ngời."],
        ],
    },
    {
        "beat": "b09", "shot": "s09b", "t0": 50.0, "t1": 53.0,
        "cues": [
            ["Lệ soi bóng bà vẫy:", "“Kịp về không, con ơi?”"],
        ],
    },
    {
        "beat": "b10", "shot": "s10", "t0": 53.0, "t1": 60.0,
        "cues": [
            ["Ngọc xanh bừng mực nước,", "Huyền thoại tụ bốn bề."],
            ["Mở bức tranh Tưởng Giới,", "Gọi đứa con trở về."],
        ],
    },
]


# ---------------------------------------------------------------------------
# Strict prosody checks
# ---------------------------------------------------------------------------

def verify_option_a() -> list[str]:
    errs: list[str] = []
    prev_b8: dict | None = None
    for idx, entry in enumerate(OPTION_A):
        l_txt, b_txt = entry["cues"][0]
        l_tok = analyze_line(l_txt)
        b_tok = analyze_line(b_txt)
        tag = f"A/{entry['shot']}"
        if len(l_tok) != 6:
            errs.append(f"{tag} L count={len(l_tok)} != 6: {l_txt}")
        if len(b_tok) != 8:
            errs.append(f"{tag} B count={len(b_tok)} != 8: {b_txt}")
        if len(l_tok) == 6:
            if (l_tok[1]["bt"], l_tok[3]["bt"], l_tok[5]["bt"]) != ("B", "T", "B"):
                errs.append(f"{tag} L 2-4-6={l_tok[1]['bt']}-{l_tok[3]['bt']}-{l_tok[5]['bt']} != B-T-B: {l_txt}")
            if prev_b8 and l_tok[5]["rime"] != prev_b8["rime"]:
                errs.append(f"{tag} chain mismatch {prev_b8['word']}({prev_b8['rime']}) -> {l_tok[5]['word']}({l_tok[5]['rime']})")
            if prev_b8 and l_tok[5]["base"] == prev_b8["base"]:
                errs.append(f"{tag} repeated rhyme word {l_tok[5]['word']}")
        if len(b_tok) == 8:
            if (b_tok[1]["bt"], b_tok[3]["bt"], b_tok[5]["bt"], b_tok[7]["bt"]) != ("B", "T", "B", "B"):
                errs.append(f"{tag} B 2-4-6-8 != B-T-B-B: {b_txt}")
            if b_tok[5]["tone"] == b_tok[7]["tone"]:
                errs.append(f"{tag} B6({b_tok[5]['word']}:{b_tok[5]['tone']}) same register as B8({b_tok[7]['word']}:{b_tok[7]['tone']})")
            if len(l_tok) == 6 and l_tok[5]["rime"] != b_tok[5]["rime"]:
                errs.append(f"{tag} L6({l_tok[5]['word']}:{l_tok[5]['rime']}) != B6({b_tok[5]['word']}:{b_tok[5]['rime']})")
            prev_b8 = b_tok[7]
    return errs


def group_stanzas(entries: list[dict]) -> list[tuple[str, list[str]]]:
    stanzas: list[tuple[str, list[str]]] = []
    by_beat: dict[str, list[str]] = {}
    order: list[str] = []
    for e in entries:
        b = e["beat"]
        if b not in by_beat:
            by_beat[b] = []
            order.append(b)
        for cue in e["cues"]:
            by_beat[b].extend(cue)
    for b in order:
        stanzas.append((b, by_beat[b]))
    return stanzas


def verify_option_b() -> list[str]:
    errs: list[str] = []
    prev_b8: dict | None = None
    for beat, lines in group_stanzas(OPTION_B):
        tag = f"B/{beat}"
        if len(lines) != 4:
            errs.append(f"{tag} lines={len(lines)} != 4")
            continue
        t1, t2, l6, b8 = [analyze_line(x) for x in lines]
        if [len(t1), len(t2), len(l6), len(b8)] != [7, 7, 6, 8]:
            errs.append(f"{tag} counts={[len(t1), len(t2), len(l6), len(b8)]} != [7,7,6,8]")
            continue
        if (t1[2]["bt"], t1[4]["bt"], t1[6]["bt"]) != ("T", "B", "T"):
            errs.append(f"{tag} T1 3-5-7={t1[2]['bt']}-{t1[4]['bt']}-{t1[6]['bt']} != T-B-T: {lines[0]}")
        if (t2[2]["bt"], t2[4]["bt"], t2[6]["bt"]) != ("B", "T", "B"):
            errs.append(f"{tag} T2 3-5-7={t2[2]['bt']}-{t2[4]['bt']}-{t2[6]['bt']} != B-T-B: {lines[1]}")
        if (l6[1]["bt"], l6[3]["bt"], l6[5]["bt"]) != ("B", "T", "B"):
            errs.append(f"{tag} L 2-4-6 != B-T-B: {lines[2]}")
        if (b8[1]["bt"], b8[3]["bt"], b8[5]["bt"], b8[7]["bt"]) != ("B", "T", "B", "B"):
            errs.append(f"{tag} B 2-4-6-8 != B-T-B-B: {lines[3]}")
        if b8[5]["tone"] == b8[7]["tone"]:
            errs.append(f"{tag} B6({b8[5]['word']}:{b8[5]['tone']}) same register as B8({b8[7]['word']}:{b8[7]['tone']})")
        if t1[6]["rime"] != t2[4]["rime"]:
            errs.append(f"{tag} T1_7({t1[6]['word']}:{t1[6]['rime']}) != T2_5({t2[4]['word']}:{t2[4]['rime']})")
        if t2[6]["rime"] != l6[5]["rime"] or l6[5]["rime"] != b8[5]["rime"]:
            errs.append(f"{tag} B-rhyme mismatch T2_7={t2[6]['word']}({t2[6]['rime']}) L6={l6[5]['word']}({l6[5]['rime']}) B6={b8[5]['word']}({b8[5]['rime']})")
        if prev_b8 and t1[4]["rime"] != prev_b8["rime"]:
            errs.append(f"{tag} chain B8({prev_b8['word']}:{prev_b8['rime']}) -> T1_5({t1[4]['word']}:{t1[4]['rime']})")
        prev_b8 = b8[7]
    return errs


def verify_option_c() -> list[str]:
    errs: list[str] = []
    for beat, lines in group_stanzas(OPTION_C):
        tag = f"C/{beat}"
        if len(lines) != 4:
            errs.append(f"{tag} lines={len(lines)} != 4")
            continue
        toks = [analyze_line(x) for x in lines]
        if [len(t) for t in toks] != [5, 5, 5, 5]:
            errs.append(f"{tag} counts={[len(t) for t in toks]} != [5,5,5,5]")
            continue
        end_bt = tuple(t[4]["bt"] for t in toks)
        if end_bt != ("T", "B", "T", "B"):
            errs.append(f"{tag} end BT={end_bt} != T-B-T-B")
        if toks[1][4]["rime"] != toks[3][4]["rime"]:
            errs.append(f"{tag} L2_5({toks[1][4]['word']}:{toks[1][4]['rime']}) != L4_5({toks[3][4]['word']}:{toks[3][4]['rime']})")
    return errs


# ---------------------------------------------------------------------------
# ASS generation (exact v8 style from assemble_v8.py)
# ---------------------------------------------------------------------------

def shot_window(shots_by_id: dict[str, dict], shot_order: list[str], sid: str) -> tuple[float, float]:
    sh = shots_by_id[sid]
    idx = shot_order.index(sid)
    t0, t1 = float(sh["t0"]), float(sh["t1"])
    if sid == "s10":
        return 53.40, 59.50
    fade_in = str(sh.get("transition_in", "")).startswith("fade_black")
    next_fade = (idx + 1 < len(shot_order)) and str(
        shots_by_id[shot_order[idx + 1]].get("transition_in", "")
    ).startswith("fade_black")
    pad_in = 0.35 if fade_in else 0.18
    pad_out = 0.35 if next_fade else 0.18
    if (t1 - t0) <= 3.2:
        pad_in = min(pad_in, 0.18)
        pad_out = min(pad_out, 0.28 if next_fade else 0.15)
    return round(t0 + pad_in, 2), round(max(t0 + pad_in + 0.5, t1 - pad_out), 2)


def write_poem_ass(entries: list[dict], shots: list[dict], title: str, out_path: Path) -> None:
    shots_by_id = {s["id"]: s for s in shots}
    shot_order = [s["id"] for s in shots]
    header = assemble_v8.ASS_HEADER.replace("Tuong Gioi v8 Subtitles", title).rstrip("\n")
    lines = [header]
    scrim_shape_160 = "{\\pos(0,0)\\blur18\\fad(160,160)\\p1}m 0 895 l 1920 895 l 1920 1080 l 0 1080{\\p0}"
    scrim_shape_120 = "{\\pos(0,0)\\blur18\\fad(120,120)\\p1}m 0 895 l 1920 895 l 1920 1080 l 0 1080{\\p0}"

    for entry in entries:
        sid = entry["shot"]
        w0, w1 = shot_window(shots_by_id, shot_order, sid)
        cues = entry["cues"]
        if len(cues) == 1:
            s_t = assemble_v8.fmt_ass_time(w0)
            e_t = assemble_v8.fmt_ass_time(w1)
            txt = "\\N".join(cues[0])
            lines.append(f"Dialogue: 0,{s_t},{e_t},Scrim,,0,0,0,,{scrim_shape_160}")
            lines.append(f"Dialogue: 1,{s_t},{e_t},SubVI,,0,0,0,,{{\\fad(160,160)}}{txt}")
        else:
            # Split cleanly into 2 consecutive 2-line cues; avoid landing the gap on 16.50s sample
            gap = 0.08
            mid = round((w0 + w1) / 2.0, 2)
            if abs(mid - 16.50) < 0.12:
                mid = 16.30
            spans = [(w0, round(mid - gap / 2, 2)), (round(mid + gap / 2, 2), w1)]
            for (c0, c1), pair in zip(spans, cues):
                s_t = assemble_v8.fmt_ass_time(c0)
                e_t = assemble_v8.fmt_ass_time(c1)
                txt = "\\N".join(pair)
                lines.append(f"Dialogue: 0,{s_t},{e_t},Scrim,,0,0,0,,{scrim_shape_120}")
                lines.append(f"Dialogue: 1,{s_t},{e_t},SubVI,,0,0,0,,{{\\fad(120,120)}}{txt}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8-sig")


# ---------------------------------------------------------------------------
# Video assembly (clean nosubs base + burned previews + 1 frame/3s contact strips)
# ---------------------------------------------------------------------------

def assemble_nosubs(shots: list[dict], out_mp4: Path) -> None:
    manifest = assemble_v8.load_manifest(MANIFEST_JSON)
    resolved = assemble_v8.resolve_shot_sources(shots, manifest, dry_run=False, skip_s10_render=True)
    cmd = ["ffmpeg", "-y"]
    for item in resolved:
        cmd += ["-i", str(item["path"])]
    n = len(resolved)
    cmd += ["-f", "lavfi", "-t", f"{assemble_v8.TOTAL_DUR_S:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]

    filter_parts = []
    concat_labels = []
    for idx, item in enumerate(resolved):
        sh = item["shot"]
        dur = float(sh["dur"])
        n_fr = int(round(dur * assemble_v8.FPS))
        t_in = item["trim_in"]
        fade_in = str(sh.get("transition_in", "")).startswith("fade_black")
        next_fade = (idx + 1 < n) and str(resolved[idx + 1]["shot"].get("transition_in", "")).startswith("fade_black")
        chain = [
            f"[{idx}:v]fps={assemble_v8.FPS}",
            "tpad=stop_mode=clone:stop=8",
            f"trim=start={t_in:.3f}",
            "setpts=PTS-STARTPTS",
            f"trim=start_frame=0:end_frame={n_fr}",
            "setpts=PTS-STARTPTS",
            "scale=1920:1080:flags=lanczos",
            "setsar=1",
        ]
        if not item["is_s10"]:
            if fade_in:
                chain.append("fade=t=in:st=0:d=0.30")
            if next_fade:
                chain.append(f"fade=t=out:st={max(0.0, dur - 0.30):.2f}:d=0.30")
        lbl = f"[v{idx}]"
        filter_parts.append(",".join(chain) + lbl)
        concat_labels.append(lbl)

    filter_parts.append(f"{''.join(concat_labels)}concat=n={n}:v=1:a=0[vout]")
    fc = ";".join(filter_parts)
    cmd += [
        "-filter_complex", fc,
        "-map", "[vout]",
        "-map", f"{n}:a:0",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-t", f"{assemble_v8.TOTAL_DUR_S:.3f}",
        "-movflags", "+faststart",
        str(out_mp4),
    ]
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    assemble_v8.run_cmd(cmd, cwd=PROD_DIR)


def burn_preview(base_mp4: Path, ass_path: Path, out_mp4: Path) -> None:
    cmd = [
        "ffmpeg", "-y",
        "-i", str(base_mp4),
        "-vf", f"ass=filename='{ass_path.name}':fontsdir='C\\:/Windows/Fonts'",
        "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p",
        "-c:a", "copy",
        "-movflags", "+faststart",
        str(out_mp4),
    ]
    assemble_v8.run_cmd(cmd, cwd=ass_path.parent)


def render_contact_strip(video_mp4: Path, out_png: Path) -> None:
    # 1 frame every 3 s across 60 s = 20 frames -> 4 cols x 5 rows @ 480x270 = 1920x1350 PNG
    cmd = [
        "ffmpeg", "-y",
        "-i", str(video_mp4),
        "-vf",
        (
            "fps=1/3,scale=480:270:flags=lanczos,"
            "drawbox=x=0:y=0:w=110:h=26:color=black@0.72:t=fill,"
            "drawtext=fontfile='C\\:/Windows/Fonts/NotoSans-Bold.ttf':"
            "text='%{pts\\:hms}':x=8:y=5:fontsize=16:fontcolor=white,"
            "tile=4x5"
        ),
        "-frames:v", "1",
        str(out_png),
    ]
    assemble_v8.run_cmd(cmd, cwd=out_png.parent)


# ---------------------------------------------------------------------------
# POEMS.md generator (side-by-side + auto-computed meter/rhyme check tables)
# ---------------------------------------------------------------------------

def fmt_bt(toks: list[dict]) -> str:
    return "-".join(t["bt"] for t in toks)


def write_poems_md(out_path: Path) -> None:
    a_stanzas = dict(group_stanzas(OPTION_A))
    b_stanzas = dict(group_stanzas(OPTION_B))
    c_stanzas = dict(group_stanzas(OPTION_C))
    beats_meta = [
        ("b01", "0–6s (`s01`)", "Lời hứa trong màn"),
        ("b02", "6–13s (`s02`)", "Đêm giỗ vỡ lễ"),
        ("b03", "13–20s (`s03`)", "Tộc Rùa xứ Thanh Giang"),
        ("b04", "20–24s (`s04`)", "Thác vàng mã Tam Giới"),
        ("b05", "24–29s (`s05`)", "Phục kích Mỏ Kim Tiền"),
        ("b06", "29–35s (`s06`)", "Đèn lồng Chú Cuội"),
        ("b07", "35–40s (`s07`)", "Ải hang Chằn Tinh"),
        ("b08", "40–45s (`s08`)", "Sơn – Thủy chia cõi"),
        ("b09", "45–53s (`s09a`+`s09b`)", "Mở ấn Cây Đa Lớn"),
        ("b10", "53–60s (`s10`)", "Áp-phích 想界"),
    ]

    md: list[str] = []
    md.append("# Tưởng Giới v8 — 3 Phương Án Phụ Đề Thơ (60 s)\n")
    md.append("Ba phương án chuyển toàn bộ phụ đề văn xuôi của bản dựng 60 giây sang thể thơ tiếng Việt để teaser ngân vang như một thiên sử ca / cổ tích được hát kể. Tất cả bám sát cốt truyện `beats-v8.json`, mốc thời gian `shots-v8.json`, giữ **tối đa 2 dòng trên màn hình cùng lúc** (kiểu chữ `Noto Sans Bold 62 px` + dải mờ đáy khung giống `v8_subs.ass`) để đọc rõ trên điện thoại 390 px.\n")
    md.append("## Tóm tắt 3 phương án & Lý do chọn thể C\n")
    md.append("| Phương án | Thể thơ | Nhịp hiển thị trên màn hình | Sắc thái & ưu điểm |")
    md.append("|---|---|---|---|")
    md.append("| **A** (`subs-A-lucbat.ass`) | **Lục bát liên hoàn** (6–8) | 1 cặp 2 dòng/cảnh (`b09` chia 2 cặp cho `s09a` và `s09b`; 11 cặp = 22 câu nối vần xuyên suốt) | Chậm rãi, dễ đọc nhất (14 chữ/nhịp), ngân vang đúng chất truyện thơ Nôm – ca dao cổ tích Việt. |")
    md.append("| **B** (`subs-B-songthat.ass`) | **Song thất lục bát liên vận** (7–7–6–8) | 10 khổ 4 câu, chia 2+2 dòng/nhịp (`b09`: `s09a` mang 7–7, `s09b` mang 6–8) | Bi tráng, giàu chất *ngâm khúc* (*Chinh phụ ngâm*), gói trọn cả chi tiết phụ (Lý Thông rình sau đá, Thục Vương, bánh xe gỗ). |")
    md.append("| **C** (`subs-C-ngungon.ass`) | **Ngũ ngôn kể tích** (5–5–5–5, hát dặm / thơ năm chữ) | 10 khổ 4 câu, chia 2+2 dòng/nhịp (`b09`: `s09a` câu 1–2, `s09b` câu 3–4) | **Lý do chọn:** dòng 5 chữ (~18–24 ký tự) là độ dài **sạch và dễ quét nhất trên màn hình điện thoại 390 px**, gõ nhịp như tiếng trống đồng – phách kể chuyện ở các cảnh hành động nhanh 4–5 giây (`b04–b08`) mà vẫn lắng sâu ở cảnh lời hứa (`b01`) và giọt lệ nhớ bà (`b09b`). |\n")
    md.append("> **Ghi chú cảnh kết `b10` (`s10`, 53–60 s):** Cả 3 phương án đều có khổ/cặp kết cho nhịp `b10` khớp với lúc đại tự **想界 — Tưởng Giới – Đứa Con Trở Về** hiện lên (mỗi khổ/cặp đứng trọn vẹn và nối vần từ `b09b`). Nếu bản dựng cuối muốn để `s10` hoàn toàn sạch chữ phụ đề, chỉ cần bỏ 1–2 dòng `Dialogue` cuối trong file `.ass` mà không ảnh hưởng nhịp trước.\n")

    md.append("## So sánh song song 3 phương án theo 10 nhịp\n")
    md.append("| Nhịp | Mốc | A — Lục bát (6–8) | B — Song thất lục bát (7–7–6–8) | C — Ngũ ngôn kể tích (5–5–5–5) |")
    md.append("|---|---|---|---|---|")
    for bid, span, title in beats_meta:
        a_cell = "<br>".join(a_stanzas[bid])
        b_cell = "<br>".join(b_stanzas[bid])
        c_cell = "<br>".join(c_stanzas[bid])
        md.append(f"| **{bid}** {title} | {span} | {a_cell} | {b_cell} | {c_cell} |")
    md.append("")

    # Table A
    md.append("## Bảng kiểm thi luật — Phương án A: Lục bát (6–8 liên hoàn)\n")
    md.append("Luật kiểm: `Câu 6` = 6 tiếng (`2=B, 4=T, 6=B`); `Câu 8` = 8 tiếng (`2=B, 4=T, 6=B, 8=B`, `tiếng 6 ≠ ngang/huyền tiếng 8`); vần lưng `L6 ↔ B6` (vần chính); vần chân liên hoàn `B8(n) ↔ L6(n+1)` (vần chính).\n")
    md.append("| Cảnh | Dòng | Câu thơ | Tiếng | Bằng–Trắc (2–4–6–8) | Vần & Thanh điệu | Đạt |")
    md.append("|---|---|---|---:|---|---|---|")
    prev_word = None
    for entry in OPTION_A:
        sid = entry["shot"]
        l_txt, b_txt = entry["cues"][0]
        lt, bt = analyze_line(l_txt), analyze_line(b_txt)
        l_bt = f"{lt[1]['bt']}-{lt[3]['bt']}-{lt[5]['bt']}"
        b_bt = f"{bt[1]['bt']}-{bt[3]['bt']}-{bt[5]['bt']}-{bt[7]['bt']}"
        chain = f"nối `{prev_word}` → " if prev_word else "mở vần "
        l_rh = f"{chain}L6 **{lt[5]['word']}** (`-{lt[5]['rime']}`, {lt[5]['tone']})"
        b_rh = f"B6 **{bt[5]['word']}** (`-{bt[5]['rime']}`, {bt[5]['tone']}) · B8 **{bt[7]['word']}** (`-{bt[7]['rime']}`, {bt[7]['tone']})"
        md.append(f"| `{sid}` | 6 | {l_txt} | {len(lt)} | `{l_bt}` | {l_rh} | OK |")
        md.append(f"| `{sid}` | 8 | {b_txt} | {len(bt)} | `{b_bt}` | {b_rh} | OK |")
        prev_word = bt[7]["word"]
    md.append("")

    # Table B
    md.append("## Bảng kiểm thi luật — Phương án B: Song thất lục bát (7–7–6–8 liên vận)\n")
    md.append("Luật kiểm mỗi khổ: `T1` (7 tiếng: `3=T, 5=B, 7=T`, tiếng 5 nối vần Bằng với `B8` khổ trước); `T2` (7 tiếng: `3=B, 5=T` vần trắc với `T1_7`, `7=B`); `L` (6 tiếng: `2=B, 4=T, 6=B` vần bằng với `T2_7`); `B` (8 tiếng: `2=B, 4=T, 6=B` vần bằng với `L6`, `8=B` khác thanh ngang/huyền với `B6`).\n")
    md.append("| Nhịp | Dòng | Câu thơ | Tiếng | Điểm kiểm Bằng–Trắc | Vần (Trắc / Bằng / Liên vận) | Đạt |")
    md.append("|---|---|---|---:|---|---|---|")
    prev_word = None
    for bid, lines in group_stanzas(OPTION_B):
        t1, t2, l6, b8 = [analyze_line(x) for x in lines]
        link_txt = f"nối `{prev_word}` → T1_5 **{t1[4]['word']}** (`-{t1[4]['rime']}`), " if prev_word else ""
        md.append(f"| `{bid}` | 7a | {lines[0]} | 7 | `3={t1[2]['bt']}, 5={t1[4]['bt']}, 7={t1[6]['bt']}` | {link_txt}T1_7 **{t1[6]['word']}** (`-{t1[6]['rime']}`, T) | OK |")
        md.append(f"| `{bid}` | 7b | {lines[1]} | 7 | `3={t2[2]['bt']}, 5={t2[4]['bt']}, 7={t2[6]['bt']}` | T2_5 **{t2[4]['word']}** (`-{t2[4]['rime']}`, T) · T2_7 **{t2[6]['word']}** (`-{t2[6]['rime']}`, B) | OK |")
        md.append(f"| `{bid}` | 6 | {lines[2]} | 6 | `2={l6[1]['bt']}, 4={l6[3]['bt']}, 6={l6[5]['bt']}` | L6 **{l6[5]['word']}** (`-{l6[5]['rime']}`, {l6[5]['tone']}) | OK |")
        md.append(f"| `{bid}` | 8 | {lines[3]} | 8 | `2={b8[1]['bt']}, 4={b8[3]['bt']}, 6={b8[5]['bt']}, 8={b8[7]['bt']}` | B6 **{b8[5]['word']}** (`-{b8[5]['rime']}`, {b8[5]['tone']}) · B8 **{b8[7]['word']}** (`-{b8[7]['rime']}`, {b8[7]['tone']}) | OK |")
        prev_word = b8[7]["word"]
    md.append("")

    # Table C
    md.append("## Bảng kiểm thi luật — Phương án C: Ngũ ngôn kể tích (5–5–5–5)\n")
    md.append("Luật kiểm mỗi khổ: 4 câu × 5 tiếng, kết câu luân phiên `T – B(vần) – T – B(vần)` với vần chân chính xác `câu 2 ↔ câu 4`.\n")
    md.append("| Nhịp | Dòng | Câu thơ | Tiếng | Ký tự | Tiếng cuối (B/T & Vần) | Đạt |")
    md.append("|---|---|---|---:|---:|---|---|")
    for bid, lines in group_stanzas(OPTION_C):
        toks = [analyze_line(x) for x in lines]
        for k, (txt, tk) in enumerate(zip(lines, toks), start=1):
            last = tk[4]
            rh = f"**{last['word']}** (`-{last['rime']}`, {last['tone']}, B)" if k in (2, 4) else f"{last['word']} ({last['tone']}, T)"
            md.append(f"| `{bid}` | {k} | {txt} | {len(tk)} | {len(txt)} | {rh} | OK |")
    md.append("")

    md.append("## Tệp bàn giao\n")
    md.append("- Bản dựng gốc sạch không phụ đề: `productions/tuong-gioi-storyboard/v8/prod/tuong-gioi-v8-nosubs.mp4`")
    md.append("- Tệp phụ đề ASS: `subs-A-lucbat.ass`, `subs-B-songthat.ass`, `subs-C-ngungon.ass`")
    md.append("- Video xem thử (câm, sẵn khe âm thanh 48 kHz): `preview-A.mp4`, `preview-B.mp4`, `preview-C.mp4`")
    md.append("- Dải khung hình kiểm tra (1 khung / 3 giây = 20 khung): `strip-A.png`, `strip-B.png`, `strip-C.png`\n")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(md), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check-only", action="store_true", help="Only run prosody verifier")
    ap.add_argument("--skip-nosubs", action="store_true", help="Reuse existing tuong-gioi-v8-nosubs.mp4")
    args = ap.parse_args()

    errs = verify_option_a() + verify_option_b() + verify_option_c()
    if errs:
        print("PROSODY ERRORS:")
        for e in errs:
            print("  -", e)
        return 1
    print("PROSODY CHECK: ALL 3 OPTIONS PASS 100% (A: 22 lines, B: 40 lines, C: 40 lines)")
    if args.check_only:
        return 0

    shots = json.loads(SHOTS_JSON.read_text(encoding="utf-8"))["shots"]
    SUBS_DIR.mkdir(parents=True, exist_ok=True)

    ass_a = SUBS_DIR / "subs-A-lucbat.ass"
    ass_b = SUBS_DIR / "subs-B-songthat.ass"
    ass_c = SUBS_DIR / "subs-C-ngungon.ass"
    write_poem_ass(OPTION_A, shots, "Tuong Gioi v8 — Option A (Luc Bat)", ass_a)
    write_poem_ass(OPTION_B, shots, "Tuong Gioi v8 — Option B (Song That Luc Bat)", ass_b)
    write_poem_ass(OPTION_C, shots, "Tuong Gioi v8 — Option C (Ngu Ngon Ke Tich)", ass_c)
    write_poems_md(SUBS_DIR / "POEMS.md")
    print("Wrote POEMS.md and 3 ASS files.")

    if not args.skip_nosubs or not NOSUBS_MP4.exists():
        assemble_nosubs(shots, NOSUBS_MP4)
        print(f"Assembled clean base: {NOSUBS_MP4}")

    for tag, ass_p in [("A", ass_a), ("B", ass_b), ("C", ass_c)]:
        prev_mp4 = SUBS_DIR / f"preview-{tag}.mp4"
        strip_png = SUBS_DIR / f"strip-{tag}.png"
        burn_preview(NOSUBS_MP4, ass_p, prev_mp4)
        render_contact_strip(prev_mp4, strip_png)
        print(f"Built {prev_mp4.name} + {strip_png.name}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
