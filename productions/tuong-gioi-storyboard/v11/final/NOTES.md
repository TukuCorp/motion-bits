# v11asm notes — 90 s v11 teaser assembly (0 cr)
Outcome: ok — `tuong-gioi-v11.mp4` (1920x1080, 90.000 s, 45,881,814 B) + `tuong-gioi-v11-1440p.mp4` (2560x1440) assembled on beats-v11 timeline, VI subs burned (b13 on card), EN srt beside; QA pass both masters, 1080p uploaded + scroll-verified in TG review.
Credits: 0 cr before/after (no Flow spend; local ffmpeg/PIL only; upload via personal /u/1 only).
Audio (t1m0 change honoured): rejected `V/audio/music-90.wav` + lullaby stem NOT used. Mix = `V/audio2/music-90.wav` (clean instrumental) + `V/audio2/stem-sfx-90.wav` (present, preferred over V/audio fallback) summed -> two-pass loudnorm: 1080p -14.13 LUFS TP -2.25 dBTP; 1440p -14.09 / -2.30; mastered WAV -14.07 / -2.56.
Files: `V/final/tuong-gioi-v11.mp4`, `tuong-gioi-v11-1440p.mp4`, `tuong-gioi-v11-en.srt`, `assemble_v11.py`, `qa_v11.py`, `work/` (segments, tags, holds, nosubs, ASS, mixsum, finals_info.json), `qa/` (qa.json, qa_report.json, qa_1440p.json, strip.png, strip_3s.png, b13_preview.png, gphotos_album.png).
QA gates (brief): ffprobe 90.000 s both; 0 black >0.3 s; 0 freeze >1 s even incl. planned holds (pushes keep them alive; holds at film 61.3-63 b10, 69-71 b11, 81.3-83 b12, 83-90 b13); LUFS within ±1 of -14; TP ≤-1. Strip viewed: strip_3s.png full + strip.png via halves (22.8 MB > ingestion limit).
Upload: gphotos_upload.py printed "uploaded batch of 1 in 82.1s" + "One item added to album" (t***@gmail.com /u/1), exit-1 label false-negative (known virtual-list issue); independent scroll verification FOUND 'Video – Landscape – 12 Dec 2026, 03:18:09' (80 labels, tab closed, tabs list empty).
Defects: b11 includes excursion start 3.8-4.5 s per user-approved plan (gods out mid-frame ~4 s, hard cut to 6.5-8 hold + 2 s pushed end-pose hold); b10/b12 end on pushed holds because usable motion < beat length (b10 wave reforms ~6.7 s, b12 eye lid closes ~6.7 s); b06 internal hard cut at 4.0 s to skip smoke blob 4-5.7 s; name-tag brush fonts (BRUSHSCI/LCALLIG/Inkfree/Segoe Print) tofu on Vietnamese stacked glyphs -> NotoSerif-BoldItalic on ink blots; summed-mix pass-1 TP +0.04 dBTP (dynamic loudnorm, final TP fine); 1080p crf20/22/24 exceeded 50 MB cap -> final crf26 (43.8 MiB).

## Trims (frame-exact @24fps, lanczos to 1920x1080, hard cuts only)
| beat | film | source take trim(s) | rationale (v11veo/v11pveo NOTES usable) |
|---|---|---|---|
| b01 | 0-6 | 1.0-7.0 | beats [1,7]; usable 0-8 |
| b02 | 6-13 | 0.5-7.5 | beats [0.5,7.5]; t2 winner, no snap-back |
| b03 | 13-20 | 0.5-7.5 + tag Cụ Rùa | beats [0.5,7.5]; usable 0-8 |
| b04 | 20-24 | 2.0-6.0 | beats [2,6]; snap tail after 6 excluded |
| b05 | 24-29 | 1.3-6.3 | usable ~0-6.3; reset tableau from ~6.5 excluded (beats [1.5,6.5] would end inside it) |
| b06 | 29-35 | 0-4.0 + hard cut 6.0-8.0 + tag Chú Cuội | usable 0-4.0 and 6.0-8.0; smoke blob 4-5.7 avoided |
| b07 | 35-43 | 0-8.0 + tag Thạch Sanh | usable 0-8 |
| b08 | 43-49 | 0.0-6.0 + tag Chằn Tinh | usable ~0-6.5, best before ~6 (beats [1,7] ends in degraded tail) |
| b09 | 49-55 | 0.0-6.0 + tag Sơn Tinh | beats [0,6]; t2 usable 0-7.3 |
| b10 | 55-63 | 0.0-6.3 + tag Thủy Tinh + hold @6.25s 1.7s (push) | usable 0-6.3; wave/gods reform from ~6.7 excluded |
| b11 | 63-71 | 0.0-4.5 + hard cut 6.5-8.0 + hold @end 2.0s (push) | brief user-approved plan |
| b11r | 71-75 | 0.0-4.0 | usable 0-4 |
| b12 | 75-83 | 0.0-6.3 + tag Thần Kim Quy + hold @6.25s 1.7s (push) | eye-open frame @6.3 held; lid closes ~6.7 excluded |
| b13 | 83-90 | plate card render (PIL) | verse card on plate; no bottom sub (text on card) |

## Picture treatment
- Name tags (T5): vertical white type on irregular black ink blot beside subject, alpha fade-in 0.75 s, fade-out last 0.6 s, per beats name_tag (b03/b06/b07/b08/b09/b10/b12). Brush-script fonts lack Vietnamese glyphs (verified tofu) -> serif-italic fallback, documented.
- Planned holds: PIL pushed stills (b10 @6.25s, b11 end pose, b12 @6.25s; 3.5%/2% push) — v9 held-beat recipe; freezedetect found 0 runs >1 s.
- b13 card: plate sparkle feather-masked (blur composite), 4% push, embers along lower edge, jade glow pulse at shell; 想界 lockup (v8 SVG paths recoloured warm-white for black plate) + divider + seal + couplet + jade subtitle revealed 0.6-3.5 s. Preview: qa/b13_preview.png.
- Subs: ASS from subs.json b01-b12 (v8 62px style + scrim; b13 text is on the card, not bottom-burned). EN sidecar: V/final/tuong-gioi-v11-en.srt.

## Audio
- Sources: V/audio2/music-90.wav (clean bed, -13.96 LUFS as delivered) + V/audio2/stem-sfx-90.wav; unnormalised sum (work/_mix_sum.wav, pass-1 I=-13.63 TP=+0.04) -> two-pass loudnorm I=-14 TP=-2.6 (dynamic) -> work/music-final-master.wav (-14.07 LUFS, TP -2.56).
- Final MP4 audio: 1080p -14.13 LUFS TP -2.25; 1440p -14.09 / -2.30 (AAC 192k/320k).

## QA (qa/qa.json + qa_report.json + qa_1440p.json)
- Both masters: pass=true all gates (dur 90.000 ±0.05, res, 24fps, black, freeze, LUFS ±1, TP ≤-1).
- Black/freeze at brief thresholds: blackdetect d=0.3 pix_th=0.10 -> 0 runs; freezedetect n=-60dB d=1.0 -> 0 runs (planned-hold pushes read as motion).
- Strips: qa/strip.png (fps=3, 270 tiles) + qa/strip_3s.png (30 tiles w/ timestamps) — opened and viewed by me (strip.png via halves; 22.8 MB exceeds single-image ingestion).
- 1080p size: crf20 91.0 MB, crf22 72.2 MB, crf24 57.6 MB (all >50 MB upload cap) -> crf26 = 45,881,814 B final. 1440p crf16 = 207,921,382 B.

## Upload
- `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" productions/tuong-gioi-storyboard/v11/final/tuong-gioi-v11.mp4` — account t***@gmail.com via /u/1/; "uploaded batch of 1 in 82.1s"; "album status: One item added to album"; script exit-1 only on its closing label check (known false-negative).
- Independent verification (`_mb/verify_v11asm_album.py`, incremental scroll): FOUND 'Video – Landscape – 12 Dec 2026, 03:18:09', 80 distinct labels; tab closed (final tabs list empty). Album: https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK. Never work account, never shared.

## Incidents
- Two server restarts interrupted encodes; orphaned ffmpeg/python completed the 1440p encode untouched (no redo of segments/nosubs). 1080p crf26 re-encode + QA + upload-verification re-driven after restarts.
- Writes confined to V/final/ (+ activeContext v11asm section). Nothing committed. 0 cr.
