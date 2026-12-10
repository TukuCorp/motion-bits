import csv, os
here = os.path.dirname(os.path.abspath(__file__))
root = "C:/Users/tukum/Downloads/motion-bits"
used = [
    ("inst", "chuong-chua_bell_trp-574663.mp3", "0.4 s temple bell"),
    ("inst", "dan-bau_phrase_molinsky-497060.mp3", "1.2 s dan bau phrase"),
    ("voice", "plate_shatter_jcsg_freesound-565642.mp3", "2.2 s ceramic accent"),
    ("inst", "substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3", "8.3 s trong dong reveal"),
    ("inst", "sao-truc_flute-night_kevp888-578505.mp3", "8.3 s sao truc reveal"),
    ("inst", "cong-chieng_gong-pagoda_kevp888-578506.mp3", "13.2 s gong swell"),
    ("inst", "trong-cai_asian-drums_kevp888-578508.mp3", "16.0 s ambush drums"),
    ("voice", "chain_whip-crack_mycompasstv_freesound-456897.mp3", "18.2 s chain whip"),
    ("voice", "boom_cinematic_qvantor_freesound-879258.mp3", "21.0 s final sting"),
]
rows = {}
for sub in ("inst", "voice"):
    with open(os.path.join(root, f"_mb/sb-audio/{sub}/LICENSES.tsv"), encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            rows[r["file"]] = r

lines = []
lines.append("# CREDITS_AUDIO — v7audio S5 pilot soundtrack (2026-12-10)\n")
lines.append("Every sound actually mixed into `score-v7-pilot.wav`, copied exactly from")
lines.append("`_mb/sb-audio/inst/LICENSES.tsv` / `_mb/sb-audio/voice/LICENSES.tsv`.\n")
lines.append("| pilot cue | file | licence | credit | source_url | date_fetched |")
lines.append("|---|---|---|---|---|---|")
for sub, fn, cue in used:
    r = rows[fn]
    lines.append(f"| {cue} | {fn} | {r['licence']} | {r['credit']} | {r['source_url']} | {r['date_fetched']} |")
lines += [
    "",
    "All hit excerpts were lightly processed before mixing (pitch −0.5 semitone,",
    "80 Hz high-pass, short room echo at 90/190 ms) in `mix_pilot.py`.",
    "",
    "## Continuous bed (fallback route — see NOTES.md)",
    "",
    "- `Yearning - Nat Keefe.mp3` (`_mb/v6audio/`), excerpt 142.0–164.0 s.",
    "  YouTube Audio Library track; the v6 hunt recorded for this track:",
    "  “No attribution is required” (`productions/tuong-gioi-storyboard/v5-v6audio.md:15`).",
    "  Author: Nat Keefe. No attribution required.",
    "",
    "## Google Flow Music terms summary (from `flowmusic_terms.png`, 2026-12-10)",
    "",
    "Screenshot of `flowmusic.app/pricing` in an own Helium tab (Free plan shown as",
    "“Current plan”): Free $0/month — daily top-up credits, 2 concurrent generations,",
    "all core features; downloads in MP3, WAV or M4A. Paid plans shown (yearly billing):",
    "Starter $6/mo, Plus $18/mo, Member $48/mo.",
    "",
    "FAQ wording captured in the screenshot (“What terms and usage policies apply to",
    "music created on Google Flow Music?”): use is subject to the Google Terms of",
    "Service and the Generative AI Prohibited Use Policy; “Google doesn't claim",
    "ownership of original content you create, and you are responsible for ensuring",
    "your inputs and use of generated outputs comply with applicable laws and",
    "third-party rights.” No Flow Music take was generated (login gate — see NOTES.md),",
    "so no Flow Music audio is mixed into this pilot.",
    "",
    "## Comparator (not mixed into the pilot)",
    "",
    "`score-v6-22s.wav` is a continuous 32.0–54.0 s excerpt of the existing",
    "`productions/tuong-gioi-storyboard/runs/score/score-v6.wav`, credited in the v6 lane.",
    "",
]
open(os.path.join(here, "CREDITS_AUDIO.md"), "w", encoding="utf-8").write("\n".join(lines))
print("wrote CREDITS_AUDIO.md")
