# v11poem NOTES — lục bát subs + À ơi lullaby
Outcome: 14 couplets (b01–b13 incl. b11r) + 4-line hát ru lullaby written by agy; POEMS.md/subs.json/subs-vi.srt/subs-en.srt built from beats-v11.json timing.
Credits: 0 cr before → 0 cr after (agy lane; no Flow/browser spend, no Helium tab opened).
Files: V/subs/{POEMS.md, subs.json, subs-vi.srt, subs-en.srt, NOTES.md}; kept inputs {agy_prompt.txt, run_agy.py, agy_raw.json, agy_run.log, build_subs_v11.py}.
Prosody fails (brief check: 6/8 syllables + vần lưng + ≤42 chars/row): 0/14 couplets — all pass; lullaby pass.
Defects: no brief-prosody fails (6/8 + vần lưng + ≤42 chars all pass); liên hoàn (informational, not in brief check) breaks into: b02, b03, b08, b09, b10, b11, b11r, b12, b13.
Re-asks to agy: 0 (first agy output passed the brief check; tone rule/liên hoàn reported in table below are informational only).
Timing: slots use beats-v11.json start/dur verbatim (0.0–90.0 s, 14 cues); b13 slot = verse-card text under 想界.

## Prosody table (brief check = Count + Vần lưng + ≤42; Tone = v8 Phương án A rule 3; Liên hoàn = syll8→next syll6, informational)

| Beat | Mốc | Câu 6 (tiếng/ký tự) | Câu 8 (tiếng/ký tự) | Vần lưng: tiếng 6 (câu 6) ↔ tiếng 6 (câu 8) | Count | Vần lưng | ≤42 | Tone (v8 A) | Liên hoàn vào | Kết |
|---|---|---|---|---|---|---|---|---|---|---|
| `b01` | 0–6s | Màn khuya bà kể Mỵ Châu, (6/24) | Bé Linh năm tuổi hẹn câu cứu nàng. (8/34) | Châu (-âu) ↔ câu (-âu) | OK | OK | OK | OK | n/a (first) | OK |
| `b02` | 6–13s | Mười năm đêm giỗ khói mờ, (6/25) | Đĩa rơi, tràng ngọc kéo bờ hồ đen. (8/34) | mờ (-ơ) ↔ bờ (-ơ) | OK | OK | OK | OK | break | OK |
| `b03` | 13–20s | Thanh Giang Rùa gửi mai lành, (6/29) | Cứu Kim Quy thoát, mở nhanh đường về. (8/37) | lành (-anh) ↔ nhanh (-anh) | OK | OK | OK | OK | break | OK |
| `b04` | 20–24s | Cổng Tam Giới mở bốn bề, (6/24) | Thác vàng mã cuốn, trăng kề Phượng bay. (8/39) | bề (-ê) ↔ kề (-ê) | OK | OK | OK | OK | PASS | OK |
| `b05` | 24–29s | Kim Tiền phục kích vây dày, (6/27) | Xích tù quật cướp, mở ngay lối rừng. (8/36) | dày (-ay) ↔ ngay (-ay) | OK | OK | OK | OK | PASS | OK |
| `b06` | 29–35s | Đèn lồng Cuội đón vui mừng, (6/27) | Bóng Hằng soi lối, sáng bừng Làng Đa. (8/37) | mừng (-ưng) ↔ bừng (-ưng) | OK | OK | OK | OK | PASS | OK |
| `b07` | 35–43s | Thạch Sanh rìu chém hang ma, (6/28) | Ôm mai Linh nép, lửa tà Chằn Tinh. (8/34) | ma (-a) ↔ tà (-a) | OK | OK | OK | OK | PASS | OK |
| `b08` | 43–49s | Chằn Tinh gục xuống tan tành, (6/29) | Cửa hang sập đổ, mai xanh soi đường. (8/36) | tành (-anh) ↔ xanh (-anh) | OK | OK | OK | OK | break | OK |
| `b09` | 49–55s | Sơn Tinh dựng núi ngang trời, (6/29) | Mưa xiên sét quất, đất dời khe sâu. (8/35) | trời (-ơi) ↔ dời (-ơi) | OK | OK | OK | OK | break | OK |
| `b10` | 55–63s | Thủy Tinh cuộn sóng rồng gào, (6/29) | Che mai Linh vượt, lũ trào mênh mông. (8/37) | gào (-ao) ↔ trào (-ao) | OK | OK | OK | OK | break | OK |
| `b11` | 63–71s | Hai thần núi sóng giao tranh, (6/29) | Giơ mai ngọc biếc, tìm nhanh lối mòn. (8/37) | tranh (-anh) ↔ nhanh (-anh) | OK | OK | OK | OK | break | OK |
| `b11r` | 71–75s | Đá bay bọt sóng quất tràn, (6/26) | Mai rùa bùng sáng, ngọc lan che mình. (8/37) | tràn (-an) ↔ lan (-an) | OK | OK | OK | OK | break | OK |
| `b12` | 75–83s | Cây Đa mai đốt bùa tàn, (6/23) | Thần Kim Quy thức, ngọc lan rễ già. (8/35) | tàn (-an) ↔ lan (-an) | OK | OK | OK | OK | break | OK |
| `b13` | 83–90s | Ngọc xanh bừng sáng nước non, (6/29) | Huyền thiêng Tưởng Giới, đứa con trở về. (8/40) | non (-on) ↔ con (-on) | OK | OK | OK | OK | break | OK |

## Lullaby check (4 lines, 6-8-6-8, starts “À ơi”)

| Dòng | Câu | Tiếng/ký tự | Vần lưng | Tone |
|---|---|---|---|---|
| 1–2 | À ơi, cháu ngủ bình an, / Bà ru cổ tích, trăng ngàn chở che. | 6/23 · 8/34 | an (-an) ↔ ngàn (-an) OK | OK |
| 3–4 | Dù qua trăm suối ngàn non, / Vòng tay bà đợi, đứa con trở về. | 6/26 · 8/32 | non (-on) ↔ con (-on) OK | OK |
| Start “À ơi”: OK | Beats b01 + b13 | EN lines: 4 | | |

## Method
- agy headless exactly as `subtitles/run_subs.py`: `agy -p <agy_prompt.txt> --dangerously-skip-permissions --print-timeout 900s`, cwd = this folder; output `agy_raw.json` + log `agy_run.log`. No 429/cap encountered.
- Lane built only: checker/builder `build_subs_v11.py` (analyzer adapted from v8 `prod/subs/build_subs.py`) → `subs.json`, `subs-vi.srt`, `subs-en.srt`, `POEMS.md`, this NOTES.md.
- EN lines are agy's own translations carried in `agy_raw.json` (single line per beat, ≤80 chars target in prompt).
