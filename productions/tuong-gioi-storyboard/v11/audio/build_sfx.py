"""v11music: build V/audio/sfx/ one-shot pack from the licensed local pool
_mb/sb-audio (inst/ + voice/, LICENSES.tsv rows copied verbatim into
sfx/LICENSES.tsv). Each file: onset-trimmed, lightly processed (v8 proven chain
unless noted), 48 kHz stereo WAV. drone.wav is locally synthesised (own work).
Run: python -X utf8 build_sfx.py"""
import csv, os, subprocess
import numpy as np

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "C:/Users/tukum/Downloads/motion-bits"
SB = os.path.join(ROOT, "_mb/sb-audio")
OUT = os.path.join(HERE, "sfx")
os.makedirs(OUT, exist_ok=True)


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
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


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


def find_onset(audio, search_start_s, max_wait_s=3.0):
    a = int(search_start_s * SR)
    seg = audio[a:a + int(max_wait_s * SR)]
    mono = np.abs(seg).max(axis=1); win = int(0.005 * SR)
    k = len(mono) // win
    energies = mono[:k * win].reshape(k, win).max(axis=1)
    idx = int(np.argmax(energies > 0.08 * energies.max()))
    return a + idx * win


def pitch_down(seg, semitones=0.5):
    factor = 2 ** (semitones / 12.0)
    n = int(len(seg) * factor)
    x = np.linspace(0, len(seg) - 1, n); idx = np.arange(len(seg))
    return np.stack([np.interp(x, idx, seg[:, c]) for c in range(2)], axis=1)


def highpass(seg, fc=80.0):
    spec = np.fft.rfft(seg, axis=0)
    freqs = np.fft.rfftfreq(len(seg), 1.0 / SR)
    gain = np.clip((freqs - fc / 2) / fc, 0.0, 1.0)
    return np.fft.irfft(spec * gain[:, None], n=len(seg), axis=0)


def room_echo(seg):
    out = seg.astype(np.float64).copy()
    for delay_ms, g in ((90, 0.10), (190, 0.05)):
        d = int(delay_ms * SR / 1000); out[d:] += seg[:-d] * g
    return out


def process(seg, pitch=0.5, hp=80.0, echo=True):
    y = pitch_down(seg.astype(np.float64), pitch) if pitch else seg.astype(np.float64)
    y = highpass(y, hp)
    return room_echo(y) if echo else y


def trim(seg, dur_s, fi=0.005, fo=0.3):
    y = seg[:int(dur_s * SR)]
    return y * fade_env(len(y), fi, fo)[:, None]


def norm_peak(seg, peak=0.85):
    p = float(np.abs(seg).max())
    return seg * (peak / p) if p > 1e-9 else seg


def licences():
    rows = {}
    for sub in ("inst", "voice"):
        with open(os.path.join(SB, sub, "LICENSES.tsv"), encoding="utf-8") as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                rows[r["file"]] = (r["licence"], r["credit"], r["source_url"])
    return rows


def synth_drone(dur_s=6.0):
    t = np.arange(int(dur_s * SR)) / SR
    y = (np.sin(2 * np.pi * 55 * t) + 0.5 * np.sin(2 * np.pi * 110 * t)
         + 0.25 * np.sin(2 * np.pi * 164.8 * t) + 0.12 * np.sin(2 * np.pi * 220 * t))
    y *= 0.85 + 0.15 * np.sin(2 * np.pi * 0.1 * t)
    y = norm_peak(y, 0.5)
    # loop crossfade 0.5 s so the file tiles under sustained cues
    xfade = int(0.5 * SR)
    y[:xfade] = y[:xfade] * np.linspace(0, 1, xfade) + y[-xfade:] * np.linspace(1, 0, xfade)
    y = y[:-xfade]
    return np.stack([y, y], axis=1)


def main():
    lic = licences()
    jobs = []  # (out_file, source_file, licence_key, builder_fn, processing_note)

    def seg_of(fname, start_fn):
        x = decode(os.path.join(SB, "inst" if fname in lic and os.path.exists(os.path.join(SB, "inst", fname)) else "voice", fname))
        return start_fn(x)

    S = {}
    gong = decode(os.path.join(SB, "inst/cong-chieng_gong-pagoda_kevp888-578506.mp3"))
    S["gong"] = norm_peak(trim(process(gong[find_onset(gong, 6.0):]), 3.5, fo=1.2))
    S["hit"] = norm_peak(trim(process(decode(os.path.join(SB, "inst/substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3"))[int(0.05 * SR):]), 1.6, fo=0.5))
    dong = decode(os.path.join(SB, "inst/substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3"))
    S["hit"] = norm_peak(trim(process(dong[find_onset(dong, 0.05):]), 1.6, fo=0.5))
    cai = decode(os.path.join(SB, "inst/trong-cai_asian-drums_kevp888-578508.mp3"))
    S["stomp"] = norm_peak(trim(process(cai[int(12 * SR):]), 0.6, fo=0.15))
    phach = decode(os.path.join(SB, "inst/substitute-phach_stickclacks_worthahep88-319217.mp3"))
    S["clap"] = norm_peak(trim(process(phach[find_onset(phach, 0.0):]), 0.4, fo=0.1))
    boom = decode(os.path.join(SB, "voice/boom_cinematic_qvantor_freesound-879258.mp3"))
    S["boom"] = norm_peak(trim(process(boom[find_onset(boom, 0.0):], hp=40.0), 1.6, fo=0.5))
    S["thunder"] = norm_peak(trim(process(boom[find_onset(boom, 0.0):], pitch=4.0, hp=30.0, echo=False), 3.5, fo=1.2))
    whoosh = decode(os.path.join(SB, "voice/whoosh_reverse-swell_qvantor_freesound-877966.mp3"))
    S["suckback"] = norm_peak(trim(process(whoosh[find_onset(whoosh, 0.0):], pitch=0.0, echo=False), 2.5, fo=0.4))
    riser_src = decode(os.path.join(SB, "voice/whoosh_reverse-swell_qvantor_freesound-877966.mp3"), atempo=0.45)
    S["riser"] = norm_peak(trim(process(riser_src[find_onset(riser_src, 0.0):], pitch=0.0, echo=False), 7.0, fo=0.6))
    wing = decode(os.path.join(SB, "voice/wing_large-bird-flutter_anebulafont_freesound-651753.mp3"))
    S["whoosh"] = norm_peak(trim(process(wing[find_onset(wing, 0.0):], pitch=0.0, echo=False) , 2.2, fo=0.6))
    horn_src = gong[find_onset(gong, 6.0):]
    horn = process(horn_src, pitch=3.0, hp=60.0, echo=False)
    S["horn"] = norm_peak(trim(horn, 3.0, fi=0.8, fo=0.8))
    chain = decode(os.path.join(SB, "voice/chain_whip-crack_mycompasstv_freesound-456897.mp3"))
    S["chain"] = norm_peak(trim(process(chain[find_onset(chain, 0.5, 1.5):]), 1.5, fo=0.3))
    coins = decode(os.path.join(SB, "voice/coins_pouring_thewoodlandnomad_freesound-363089.mp3"))
    S["coins"] = norm_peak(trim(process(coins[find_onset(coins, 0.0):]), 2.4, fo=0.6))
    plate = decode(os.path.join(SB, "voice/plate_shatter_jcsg_freesound-565642.mp3"))
    S["plate"] = norm_peak(trim(process(plate[find_onset(plate, 0.0):]), 1.2, fo=0.3))
    S["drone"] = synth_drone()

    source_of = {
        "gong": "cong-chieng_gong-pagoda_kevp888-578506.mp3",
        "hit": "substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3",
        "stomp": "trong-cai_asian-drums_kevp888-578508.mp3",
        "clap": "substitute-phach_stickclacks_worthahep88-319217.mp3",
        "boom": "boom_cinematic_qvantor_freesound-879258.mp3",
        "thunder": "boom_cinematic_qvantor_freesound-879258.mp3",
        "suckback": "whoosh_reverse-swell_qvantor_freesound-877966.mp3",
        "riser": "whoosh_reverse-swell_qvantor_freesound-877966.mp3",
        "whoosh": "wing_large-bird-flutter_anebulafont_freesound-651753.mp3",
        "horn": "cong-chieng_gong-pagoda_kevp888-578506.mp3",
        "chain": "chain_whip-crack_mycompasstv_freesound-456897.mp3",
        "coins": "coins_pouring_thewoodlandnomad_freesound-363089.mp3",
        "plate": "plate_shatter_jcsg_freesound-565642.mp3",
        "drone": "(synthesised for v11music, no source sample)",
    }
    notes = {
        "gong": "v8 chain: pitch -0.5 st, HP80, room echo; onset @6.0s; 3.5s",
        "hit": "v8 chain; onset; 1.6s",
        "stomp": "v8 chain; trong-cai segment @12.0s; 0.6s single thump",
        "clap": "v8 chain; onset; 0.4s stick-clack as clap substitute (no clap in pool)",
        "boom": "v8 chain but HP40; 1.6s",
        "thunder": "boom source pitched -4 st, HP30, no echo; 3.5s (no thunder file in pool; derived)",
        "suckback": "reverse-swell source as-is (HP80, no echo/pitch); 2.5s swell into a hit",
        "riser": "reverse-swell slowed x0.45 (atempo); ~7.0s build (long risers b09/b10: tile/stretch in asm)",
        "whoosh": "large-bird wing flutter as whoosh substitute (no forward whoosh in pool); 2.2s",
        "horn": "gong source pitched -3 st, slow 0.8s attack (no horn in pool; derived swell substitute); 3.0s",
        "chain": "v8 chain; onset 0.5-2.0s window; 1.5s",
        "coins": "v8 chain; 2.4s",
        "plate": "v8 chain; 1.2s ceramic break (b02 bowl)",
        "drone": "local synthesis: A1 55Hz + harmonics, 0.1Hz tremolo, 5.5s loop crossfade; own work",
    }
    rows = []
    for name, audio in S.items():
        out = os.path.join(OUT, f"{name}.wav")
        write_wav(audio, out)
        src = source_of[name]
        if src in lic:
            licence, credit, url = lic[src]
        else:
            licence, credit, url = "Own synthesis (v11music lane)", "v11music", "(none)"
        rows.append({"file": f"{name}.wav", "source_file": src, "licence": licence,
                     "credit": credit, "source_url": url, "processing": notes[name],
                     "duration_s": round(len(audio) / SR, 3)})
        print(name, round(len(audio) / SR, 2), "s ->", out, flush=True)
    with open(os.path.join(OUT, "LICENSES.tsv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader(); w.writerows(rows)
    json.dump(rows, open(os.path.join(OUT, "pack.json"), "w", encoding="utf-8"), indent=2) if False else None
    print("done", len(rows), "files")


if __name__ == "__main__":
    main()
