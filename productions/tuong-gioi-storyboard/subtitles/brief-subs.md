# Brief: narrator subtitles for the Tưởng Giới 60 s teaser

You are writing on-screen narration (subtitles only; no voice-over) for a 60-second teaser of the Vietnamese fantasy novel *Tưởng Giới – Đứa Con Trở Về* (Nhất Quang, 2022). The same lines are used for two versions (ink-wash and flat motion-comic).

Read first: `../beats.json` (beats, timing, scenes, music mood) and `../../tuong-gioi/research.md` (story facts with sources). Look at the panels in `../panels/ink/` for each beat.

## Decided
- Narrator: classic third-person **trailer narrator** (e.g. the register of "Có một thế giới…"), not Linh, not the grandmother.
- Vietnamese lines are burned into the video; English goes to a separate .srt for YouTube CC.
- Exactly 8 lines, one per slot below. No text during the action highlight (33–45 s) or the title (55–60 s).

## Slots (times are fixed; write to fit them)
- **s1** · b01 · 0.4–3.6 s · Hook: a warrior-chosen-one is being broken by dark magic. Ominous, a question.
- **s2** · b02 · 4.5–8.6 s · Introduce the grandmother's fairy tales and a destiny spoken over Linh.
- **s3** · b04 · 13.3–16.3 s · Loss: grandmother gone 10 years; the death-anniversary; Linh alone. Ends before the 16.5 s silence.
- **s4** · b05 · 17.4–20.8 s · The fall into the world built from what people believe (tín lực).
- **s5** · b06 · 21.3–24.7 s · Tưởng Giới revealed; the Turtle clan; Linh is the chosen Sử Tướng.
- **s6** · b08 · 29.5–32.7 s · The fairy tales she grew up with are alive here (Cuội, Hằng). Calm before the highlight.
- **s7** · b10 · 45.5–50.5 s · The mission: free Thần Kim Quy sealed in the great banyan.
- **s8** · b11 · 51.5–54.7 s · The stake: she can only return home if she completes the mission. Question, unresolved.

## Rules
1. Vietnamese: natural literary Vietnamese with correct diacritics, ≤ 42 characters per line, max 2 lines per slot, reading speed ≤ 15 characters/second for the slot's duration (count it and report it).
2. Only story facts supported by research.md (VERIFIED/CLAIMED rows). Do not invent plot, names, or the ending. Use the book's own terms: Tưởng Giới, Sử Tướng, Dương thế/Dương gian, tín lực, Thần Kim Quy, Cây Đa Lớn, Tộc Rùa.
3. The 8 lines must read as one arc: hook → tale → loss → fall → chosen → wonder → mission → "will she return?". The last line should echo the subtitle *Đứa Con Trở Về* without stating the title.
4. English: idiomatic trailer English, not a literal gloss; same timing.
5. Give 2 alternative Vietnamese lines per slot as well, so the reviewer can swap.

## Burn-in size (for the video lane)
Ink: brush script, white, no box, 40 px at 1080p, bottom margin 7%. Flat: serif, cream on lacquer-red band, 34 px at 1080p, bottom margin 7%.

## Output (write these files in this folder, UTF-8)
- `subs.json`: {"narrator":"trailer","slots":[{"id","beat","start","end","vi","en","alt_vi":[..2],"cps":number}]}
- `tuong-gioi.vi.srt` and `tuong-gioi.en.srt` (standard SRT, the 8 slots).
- `NOTES.md`: one line per slot on why the wording and which research row backs it.

## Done when
subs.json parses; 8 slots with the exact times above; every vi line ≤ 42 chars/line and cps ≤ 15; both SRT files have 8 cues. Re-check before finishing. Reply with the file list only.
