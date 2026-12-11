"""v11music: 90.000 s trailer score master -> music-90.wav (-14 LUFS, TP<=-2.5).

Bed: Flow Music cand3 (raw/cand3.wav) from 0.000 s (natural intro), tempo-conformed
80.4 -> 80.0 BPM (atempo 0.99502, measured in analyze_candidates.py). Gain ride
(+0..+3 dB toward b11), bed-only dip -14 dB 64.60-65.20 (suckback breath before the
b11 biggest hit at 65.25), hard cut at 79.50 (b12 eye opening, M5) covered by the
beats suckback SFX; bed silent 79.5-90.
Lullaby: Flow VI vocal track (raw/lullaby-vi.wav, POEMS.md À ơi lines submitted
verbatim; conformed 82.7 -> 80.0 by folded estimate), offset +1.2 s (skips leading
silence). States per beats-v11.json lullaby.states: clean b01/b13, reverbed b02,
muffled (HP300/LP3000, M4) b03-b12 at low gains, drowned b11, surfacing b11r,
silent 79.5-83; b13 replays the opening phrase (source 1.2-8.2 s) clean and alone.
SFX: every beats-v11.json sfx cue placed at start+t from sfx/ pack (drone cues =
drone bed layer, not one-shots) + documented lane extras (plate @8.25, coins @20.3,
chain @26.8, boom under b11 hit @65.25).
Master: two-pass loudnorm, TP ceiling -2.8 dBTP (v8bcb lesson), I iterated to land
measured -14 LUFS. Stems (pre-master) written for v11asm: stem-bed-90.wav,
stem-lullaby-90.wav, stem-sfx-90.wav. Also writes grid.json + mix-results.json.
Helpers adapted from v8 lanes/v8bcb/mix_v8.py (proven onsets/processing).
Run: python -X utf8 mix_v11.py"""
import json, os, subprocess
import numpy as np

SR = 48000
DUR = 90.0
N = int(DUR * SR)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "C:/Users/tukum/Downloads/motion-bits"
BEATS = os.path.join(ROOT, "productions/tuong-gioi-storyboard/v11/beats-v11.json")
BED_SRC = os.path.join(HERE, "raw/cand3.wav")
VOC_SRC = os.path.join(HERE, "raw/lullaby-vi.wav")
SFX_DIR = os.path.join(HERE, "sfx")
OUT_WAV = os.path.join(HERE, "music-90.wav")
RAW_MIX = os.path.join(HERE, "raw-mix-90.wav")
BED_BPM_MEAS = 80.4
VOC_BPM_FOLDED = 82.7
CUT_S = 79.5
BIGGEST_HIT_S = 65.25


def decode(path, atempo=None):
    af = ""
    if atempo:
        chain, f = [], atempo
        while f < 0.5:
            chain.append("atempo=0.5"); f /= 0.5
        while f > 2.0:
            chain.append("atempo=2.0"); f /= 2.0
        chain.append(f"atempo={f}")
        af = ",".join(chain) + ","
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-af", af + "aresample=48000",
           "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy().astype(np.float64)


def write_wav(audio, path):
    pcm = (np.clip(audio, -1, 1) * 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ac", "2",
                    "-ar", str(SR), "-i", "-", path], input=pcm.tobytes(), check=True)


def fade_env(n, fade_in_s, fade_out_s):
    env = np.ones(n, dtype=np.float64)
    fi = min(n, int(fade_in_s * SR)); fo = min(n, int(fade_out_s * SR))
    if fi > 0:
        env[:fi] *= 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fi))
    if fo > 0:
        env[-fo:] *= 0.5 - 0.5 * np.cos(np.linspace(np.pi, 0, fo))
    return env


def apply_dip(bed, start_s, end_s, depth_db, ramp_s):
    n = len(bed); dip = np.ones(n); rel = 10 ** (depth_db / 20.0)
    a, b = int(start_s * SR), int(end_s * SR); ramp = int(ramp_s * SR)
    dip[a:b] = rel
    dip[max(0, a - ramp):a] = np.linspace(1.0, rel, a - max(0, a - ramp))
    dip[b:b + ramp] = np.linspace(rel, 1.0, ramp)
    return bed * dip[:, None]


def env_from_points(points, n=N):
    """points: [(t_s, value)] linear-interp per sample (values are linear gains/amounts)."""
    ts = np.array([p[0] for p in points]); vs = np.array([p[1] for p in points])
    t = np.arange(n) / SR
    return np.interp(t, ts, vs)


def db_env(points_db, n=N):
    return env_from_points([(t, 10 ** (db / 20.0)) for t, db in points_db], n)


def bandpass_muffle(seg):
    """M4 far-radio: HP ~300 Hz + LP ~3 kHz, smooth brickwall-ish FFT gains."""
    spec = np.fft.rfft(seg, axis=0)
    freqs = np.fft.rfftfreq(len(seg), 1.0 / SR)
    hp = np.clip((freqs - 150) / 300, 0.0, 1.0)
    lp = np.clip((4500 - freqs) / 1500, 0.0, 1.0)
    g = hp * lp
    return np.fft.irfft(spec * g[:, None], n=len(seg), axis=0)


def echo(seg, taps):
    out = seg.copy()
    for delay_ms, g in taps:
        d = int(delay_ms * SR / 1000); out[d:] += seg[:-d] * g
    return out


def add_hit(mix, seg, at_s, target_peak, dur_s, fade_out_s=0.15):
    seg = seg[:int(dur_s * SR)]
    peak = float(np.abs(seg).max())
    if peak > 1e-6:
        seg = seg * (target_peak / peak)
    seg = seg * fade_env(len(seg), 0.005, fade_out_s)[:, None]
    start = int(round(at_s * SR)); n = min(len(seg), len(mix) - start)
    if n > 0:
        mix[start:start + n] += seg[:n]
    return {"at_s": at_s, "target_peak": target_peak, "dur_s": dur_s, "placed_s": n / SR}


def loudnorm_two_pass_tp(raw_path, out_path, target_i=-14.0, target_tp=-2.8):
    meas = ["ffmpeg", "-v", "info", "-i", raw_path, "-af",
            f"loudnorm=I={target_i}:TP={target_tp}:LRA=11:print_format=json", "-f", "null", "-"]
    r = subprocess.run(meas, capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = r.stderr[r.stderr.rfind("[Parsed_loudnorm"):]
    m = json.loads(tail[tail.find("{"):tail.rfind("}") + 1])
    lin = "true" if float(m["input_tp"]) <= target_tp else "false"
    finals = ":".join(["measured_I=%s" % m["input_i"], "measured_TP=%s" % m["input_tp"],
                       "measured_LRA=%s" % m["input_lra"], "measured_thresh=%s" % m["input_thresh"],
                       "offset=%s" % m["target_offset"], "linear=%s" % lin])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw_path, "-af",
                    f"loudnorm=I={target_i}:TP={target_tp}:LRA=11:" + finals,
                    "-c:a", "pcm_s16le", "-ar", "48000", out_path], check=True)
    return m


def loudnorm_measure(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af",
                        "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = r.stderr[r.stderr.rfind("[Parsed_loudnorm"):]
    return json.loads(tail[tail.find("{"):tail.rfind("}") + 1])


def main():
    beats = json.load(open(BEATS, encoding="utf-8"))["beats"]
    pack = {name: decode(os.path.join(SFX_DIR, f"{name}.wav")) for name in
            ["hit", "boom", "thunder", "suckback", "riser", "whoosh", "horn",
             "stomp", "clap", "gong", "chain", "coins", "plate", "drone"]}

    # ---------- bed ----------
    bed_full = decode(BED_SRC, atempo=80.0 / BED_BPM_MEAS)
    bed = bed_full[:N].copy()
    assert len(bed) == N
    bed *= 0.60
    ride = db_env([(0, 0), (20, 0), (35, 1), (55, 1.5), (63, 2), (71, 1), (75, 0), (79.3, 0), (79.5, -60), (90, -60)])
    bed *= ride[:, None]
    bed = apply_dip(bed, 64.35, 65.20, -18.0, 0.20)   # suckback breath before biggest hit
    bed[int(CUT_S * SR):] = 0.0                        # M5 cut at the eye (b12)
    bed = bed * fade_env(N, 0.3, 0.0)[:, None]

    # ---------- lullaby voice ----------
    voc_full = decode(VOC_SRC, atempo=80.0 / VOC_BPM_FOLDED)
    off = int(1.2 * SR)
    segA = voc_full[off:off + int(79.5 * SR)]
    segB = voc_full[off:off + int(7.0 * SR)]
    peak = float(np.abs(voc_full[off:off + int(90 * SR)]).max())
    sc = 0.60 / peak if peak > 1e-9 else 1.0
    voice_clean = np.zeros((N, 2))
    voice_clean[:len(segA)] += segA * sc
    voice_clean[int(83 * SR):int(83 * SR) + len(segB)] += segB * sc
    voice_clean *= fade_env(N, 0.2, 1.2)[:, None]
    gain_points = [(0, 1.0), (6, 1.0), (8, 0.70), (13, 0.70), (15, 0.30), (20, 0.30),
                   (22, 0.26), (24, 0.28), (35, 0.28), (36, 0.26), (49, 0.26), (63, 0.26),
                   (65, 0.12), (71, 0.12), (72.5, 0.40), (75, 0.40), (76, 0.22),
                   (79.5, 0.0), (82.9, 0.0), (83.4, 1.0), (90, 1.0)]
    g_voice = env_from_points(gain_points)
    voice_muffled = bandpass_muffle(voice_clean)
    muffle_pts = [(0, 0.0), (12, 0.2), (14, 1.0), (79, 1.0), (82.9, 1.0), (84, 0.0), (90, 0.0)]
    m_amt = env_from_points(muffle_pts)
    voice_verb = echo(voice_clean, [(180, 0.25), (340, 0.15), (520, 0.08)])
    voice_light_echo = echo(voice_clean, [(90, 0.10), (190, 0.05)])
    verb_pts = [(0, 0.15), (6, 0.15), (7, 0.85), (13, 0.85), (15, 0.15), (79, 0.15), (82.9, 0.0), (83.4, 0.15), (90, 0.15)]
    v_amt = env_from_points(verb_pts)
    # reverbed layer: strong echo in b02, light room echo elsewhere (amount mixes the two)
    verb_layer = voice_verb * v_amt[:, None] + voice_light_echo * (1 - v_amt)[:, None] * 0.6
    voice = (voice_clean * (1 - m_amt)[:, None] + voice_muffled * m_amt[:, None]) * g_voice[:, None] + verb_layer * g_voice[:, None]

    # ---------- SFX stem ----------
    sfx = np.zeros((N, 2))
    drone_src = pack["drone"]
    tiles = int(np.ceil(N / len(drone_src)))
    drone_layer = np.tile(drone_src, (tiles, 1))[:N]
    drone_g = env_from_points([(0, 0.10), (79, 0.10), (79.5, 0.13), (83, 0.13), (84, 0.06), (90, 0.06)])[:, None]
    sfx += drone_layer * drone_g

    PEAKS = {"hit": 0.45, "boom": 0.42, "thunder": 0.42, "suckback": 0.34, "riser": 0.20,
             "whoosh": 0.30, "horn": 0.30, "stomp": 0.30, "clap": 0.28}
    DUR_PLACE = {("riser", "b06"): 3.5, ("riser", "b09"): 6.3, ("riser", "b10"): 6.3, ("riser", "b12"): 3.0}
    placements = []
    for b in beats:
        for cue in b.get("sfx", []):
            t_abs = round(b["start"] + cue["t"], 3)
            typ = cue["type"]
            if typ == "drone":
                placements.append({"beat": b["id"], "t_s": t_abs, "type": typ,
                                   "file": None, "note": "drone bed layer (score-inherent); see drone layer in sfx stem"})
                continue
            peak = PEAKS[typ]
            if b["id"] == "b11" and typ in ("hit", "thunder"):
                peak = 0.62 if typ == "hit" else 0.55
            dur = DUR_PLACE.get((typ, b["id"]), 2.2 if typ in ("riser",) else
                                {"hit": 1.6, "boom": 1.6, "thunder": 3.5, "suckback": 2.2,
                                 "whoosh": 2.2, "horn": 3.0, "stomp": 0.6, "clap": 0.4}.get(typ, 2.0))
            fo = {"thunder": 1.2, "horn": 0.8, "riser": 0.6, "suckback": 0.4}.get(typ, 0.3)
            info = add_hit(sfx, pack[typ], t_abs, peak, dur, fo)
            placements.append({"beat": b["id"], "t_s": t_abs, "type": typ, "file": f"sfx/{typ}.wav", **info})
    extras = [
        {"beat": "b02", "t_s": 8.25, "type": "plate", "file": "sfx/plate.wav",
         "note": "lane extra: ceramic bowl-break under the beats boom cue"},
        {"beat": "b04", "t_s": 20.3, "type": "coins", "file": "sfx/coins.wav",
         "note": "lane extra: paper-money stream under the whoosh"},
        {"beat": "b05", "t_s": 26.8, "type": "chain", "file": "sfx/chain.wav",
         "note": "lane extra: chain whip after the shell swing hit"},
        {"beat": "b11", "t_s": BIGGEST_HIT_S, "type": "boom", "file": "sfx/boom.wav",
         "note": "lane extra: boom completes the biggest-hit stack (hit+thunder from beats)"},
    ]
    for e in extras:
        info = add_hit(sfx, pack[e["type"]], e["t_s"], 0.25 if e["type"] == "plate" else
                       0.18 if e["type"] == "coins" else 0.30 if e["type"] == "chain" else 0.50,
                       1.2 if e["type"] == "plate" else 2.4 if e["type"] == "coins" else
                       1.5 if e["type"] == "chain" else 1.6, 0.3)
        placements.append({"beat": e["beat"], "t_s": e["t_s"], "type": e["type"], "file": e["file"], **info, "note": e["note"]})
    placements.sort(key=lambda p: p["t_s"])

    # ---------- master ----------
    mix = bed + voice + sfx
    raw_peak = float(np.abs(mix).max())
    print("raw peak", round(raw_peak, 3), flush=True)
    if raw_peak > 0.95:
        mix = mix * (0.95 / raw_peak)
    write_wav(mix, RAW_MIX)
    write_wav(bed, os.path.join(HERE, "stem-bed-90.wav"))
    write_wav(voice, os.path.join(HERE, "stem-lullaby-90.wav"))
    write_wav(sfx, os.path.join(HERE, "stem-sfx-90.wav"))

    target_i = -14.0
    meas = None
    for attempt in range(4):
        loudnorm_two_pass_tp(RAW_MIX, OUT_WAV, target_i, target_tp=-2.8)
        meas = loudnorm_measure(OUT_WAV)
        print(f"attempt {attempt} target_i {target_i} -> measured I {meas['input_i']} TP {meas['input_tp']}", flush=True)
        delta = float(meas["input_i"]) - (-14.0)
        if abs(delta) <= 0.05 and float(meas["input_tp"]) <= -2.5:
            break
        target_i = round(target_i - delta, 2)

    grid = {
        "bpm": 80.0,
        "beats_per_bar": 4,
        "beat_s": 0.75,
        "bar_s": 3.0,
        "offset_s": 0.0,
        "duration_s": DUR,
        "downbeats_s": [round(3.0 * i, 3) for i in range(30)],
        "beats_s": [round(0.75 * i, 3) for i in range(120)],
        "act_turns_s": {"b02_fall_downbeat": 6.0, "b07_act3_downbeat": 35.25,
                        "b11_clash_hit": BIGGEST_HIT_S, "b12_eye_cut": CUT_S, "b13_lullaby_alone": 83.0},
        "hit_times_s": sorted({p["t_s"] for p in placements if p["file"]}),
        "measured_bed_bpm_raw": BED_BPM_MEAS,
        "bed_tempo_conform": round(80.0 / BED_BPM_MEAS, 5),
        "measured_vocal_bpm_folded": VOC_BPM_FOLDED,
        "vocal_tempo_conform": round(80.0 / VOC_BPM_FOLDED, 5),
        "key_intent": "D minor (prompted in Flow for bed and vocal; chroma estimate did not confirm - see NOTES.md)",
        "snap_tolerance_s": 0.375,
        "note": "Grid at exactly 80.0 BPM after tempo-conforming the chosen bed (cand3, raw 80.4) and vocal stems; beat starts in beats-v11.json snap to this grid within +-0.375 s.",
    }
    json.dump(grid, open(os.path.join(HERE, "grid.json"), "w", encoding="utf-8"), indent=2)
    results = {"bed": "raw/cand3.wav @0.000s (Flow id 0b170945-45c6-47d3-839a-8a5aa08a6227)",
               "vocal": "raw/lullaby-vi.wav (Flow id 59086447-bfdb-42da-acdd-254fc8180e35), offset +1.2s",
               "raw_peak_pre_guard": raw_peak, "target_i_final": target_i,
               "final_loudnorm_measure": meas, "placements": placements,
               "n_cues_total": len(placements),
               "n_cues_with_files": sum(1 for p in placements if p["file"])}
    json.dump(results, open(os.path.join(HERE, "mix-results.json"), "w", encoding="utf-8"), indent=2)
    print("done", json.dumps({k: results[k] for k in ("raw_peak_pre_guard", "target_i_final", "final_loudnorm_measure", "n_cues_total", "n_cues_with_files")}), flush=True)


if __name__ == "__main__":
    main()
