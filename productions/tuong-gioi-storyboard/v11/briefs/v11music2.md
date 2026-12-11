# Brief v11music2: v8-style B→C→B instrumental score for v11, 90 s, NO sung vocal (Flow Music, 0 cr)
## Goal
`V/audio2/music-90.wav` (exactly 90.000 s, −14 LUFS two-pass, TP ≤ −2.5) + `V/audio2/grid.json` + `V/audio2/NOTES.md`, in parallel with assembly.
## Why
User: the v11music track with the sung lullaby "messed up the music, both sucked"; the v8 track (`v8/prod/final/music-new/music-BCB.wav`, brief `v8/prod/briefs/v8bcb.md`, lane notes `v8/prod/lanes/v8bcb/NOTES.md`) is better. Make an improved, longer version of that style.
## How
- Read v8bcb brief + NOTES and reuse its prompt wording (B "Hành trình": đàn tranh ostinato + trống cơm, warm; C "Sử thi": trống đồng/taiko-style drums, low strings, wordless choir). Instrumental only, **no words, no sung lullaby**. The lullaby may appear only as an instrumental motif (đàn bầu or sáo trúc) at the very start and end.
- Arc on the v11 timeline (`V/beats-v11.json` start/dur): 0–13 s B tender (b01, b02); 13–35 s B rising (b03–b06); 35–49 s C enters (b07–b08 Thạch Sanh); 49–79 s C full and biggest (b09–b11r Sơn – Thủy; suckback/silence ~0.5 s right before b11 at 63 s, biggest hit on 63.0); 79–83 s music cuts out at Kim Quy's eye in b12 (check exact time in beats JSON) leaving SFX; 83–90 s B theme returns warm on the verse card.
- Up to 4 candidates (BPM 80, ≥ 92 s, extend tools if needed); pick by ebur128 short-term loudness per 5 s following that arc and B melody audible at start and end. Copy `v8/prod/lanes/v8audio/mix_v8.py` and `measure_final.py` as base. Hits from the existing licensed SFX pack `V/audio/sfx/` (LICENSES.tsv) may be laid at the major cuts in a separate stem `V/audio2/stem-sfx-90.wav`; keep the music file itself clean.
- Upload `music-90-review.mp4` (still = `V/design/style_anchor_B.png`) to TG review.
## Constraints
- Flow Music in the user's signed-in Helium (flowmusic.app); free only, stop if any cost shows; never sign in/switch/2FA/captcha. ONE Helium tab, closed in finally. Another lane (v11asm) runs at the same time but does not use the browser until its final upload; if a browse call reports another tab busy, wait and retry.
- NOTES.md starts with ≤10 summary lines.
## Out of scope
Mixing to picture (v11asm does it).
## Report-back (mandatory last action)
`hc send t1m0 "v11music2 finished: 90.0 s, <lufs> LUFS, arc ok=<y/n>, notes V/audio2/NOTES.md"`
