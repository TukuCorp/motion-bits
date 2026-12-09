# v6 Music Pick (`runs/score/cand-*.wav`)

Listened directly to all five 60.000 s fitted WAVs (`runs/score/cand-*.wav`) and inspected their 1 s RMS energy plots (`runs/score/cand-*.energy.png`) against the `beats.json` cut timeline (`b01 0–4, b02 4–9, b03 9–13, b04 13–17, b05 17–21, b06 21–25, b07 25–29, b08 29–33, b09a 33–37, b09b 37–41, b09c 41–45, b10 45–51, b11 51–55, b12 55–60`).

All five candidates are verified single continuous excerpts with **no audible internal edits, loops, or splices** (`continuity = 5` across the board).

## Scoreboard (1–5)

| cand | title (artist) | continuity | mood fit | arc | cut fit | mix quality | total (/25) | ear-check genre / timbre |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **cand-2** | **Samurai Showdown** (Sir Cubworth) | 5 | 5 | 4 | 4 | 5 | **23** | East-Asian plucked lute/shamisen, taiko war drums, breathy bamboo flute; natural quiet plucked resolve at 54–60 s. |
| cand-3 | Yearning (Nat Keefe) | 5 | 4 | 2 | 3 | 4 | 18 | Southeast-Asian chime/marimba ostinato + mournful bowed fiddle (`đàn nhị`/erhu feel); gentle plateau, no action peak. |
| cand-5 | Curse Of Old (Density & Time) | 5 | 2 | 4 | 3 | 4 | 18 | Western orchestral fast string staccato trailer build; strong loudness ramp to 51–55 s, wrong cultural/gothic tone. |
| cand-4 | Temple Of Freedom (Hanu Dixit) | 5 | 2 | 3 | 3 | 4 | 17 | Indian temple bells, tabla/dhol, shehnai, and prominent South-Asian male vocals (45–60 s); clashes with Vietnamese ink-wash setting. |
| cand-1 | A Flute's Mourning (Aakash Gandhi) | 5 | 1 | 2 | 2 | 4 | 14 | Modern hip-hop/trap beat (808 sub, hi-hat rolls, trap snare) with South-Asian vocal chops + flute; wrong genre. |

## Winner: `cand-2` — *Samurai Showdown* (Sir Cubworth)

### Why it wins
- **Unmatched mood & instrumentation fit (5/5):** The only candidate that genuinely sounds like an East-Asian ink-wash animated war/fantasy score — plucked strings, deep booming drums, and a soaring, breathy bamboo flute that evokes the `trống cái` + `sáo trúc` palette in `beats.json`.
- **Natural beginning-middle-end arc (4/5):** Opens with tense plucked strings and spaced drum hits, drives into a fierce flute-and-drum climax across the battle beats (`b07`–`b09c`, peaking right on `b09b` Sơn Tinh vs Thủy Tinh at `37 s`), and **musically resolves** at `54–60 s` into sparse plucked strings and a final resonant hit right under the `TƯỞNG GIỚI` title card (every other candidate relies on an artificial end fade-out).
- **Zero continuity defects & crisp mix (5/5, 5/5):** Completely seamless single take, clean transients, rich low drums without mud (`-14.0 LUFS`, `-2.0 dBTP`).
- **Why the others lose on actual listen:** `cand-1` is a modern trap/hip-hop beat; `cand-4` is unmistakably Indian devotional/Bollywood music with loud vocals over `b10`–`b12`; `cand-5` is a Western gothic-thriller string ostinato that clashes with Grandma's lullaby (`b02`) and grief (`b04`); `cand-3` has lovely Asian-folk timbre (`đàn nhị`-like melody) but stays flat and meditative with no action escalation or climax.

### Recommended Fit Adjustments for `cand-2`
1. **Optional window shift (`-5 s` to `-8 s`, i.e., `37–97 s` or `40–100 s` instead of `45–105 s`):** Currently the 5 s peak block lands at `35–40 s` (`b09b`) and the quiet resolve arrives at `54 s`. Shifting the excerpt ~5 s earlier moves the flute/drum climax closer to `41–46 s` (`b09c` Legends assemble → `b10` Kim Quy) while landing the sparse plucked resolve cleanly on `b12` (`55–60 s`) — verify the 5 s earlier start still opens quietly over `b01`/`b02`.
2. **Gentle opening attenuation (`-3 dB` shelf/dip on `4–17 s`):** The spaced drum hits at `4–16 s` are slightly punchy over `b02` (Grandma's tale) and `b04` (grief); a gentle, slow volume contour (no cuts) ducking `b02`–`b04` by `2–3 dB` before swelling into `b05` (`17 s`) will let the quiet opening breathe while preserving 100% musical continuity.
