# Brief inst: Vietnamese traditional instrument recordings

Folder: this folder (`productions/tuong-gioi-storyboard/audio/`). Output file: `sb-inst.md`. Downloads go in `C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio/inst/` (git-ignored). Today is 2026-12-08 (Asia/Ho_Chi_Minh).
Context: we are scoring a 60 s animated teaser for the Vietnamese fantasy novel *Tưởng Giới*. The cue sheet is in `../beats.json` → `music` (read `music.inst`, `music.motifs`, `music.hits`, `music.beats`). An overnight agent will build the score from real recordings, so we need **free-licence audio** we can legally put in a public YouTube video. Another agent (`voice`) covers voices (lullaby hum, chant/choir) and sound effects; stay on Vietnamese traditional instrument recordings.
Out of scope: composing or mixing music; writing to `../site/`, `../panels/` or the other lane's file; paid sites; anything requiring login or an account; AI-generated "Vietnamese" music.
Decided (do not re-open): no self-recording by the user; licence must allow commercial use and modification. Acceptable: CC0, Public Domain, CC-BY (record the exact credit line), Pixabay Content License. Not acceptable: CC-BY-NC, CC-BY-ND, "personal use only", unknown licence, YouTube rips.

## Task
1. Sounds to find (one row group each): đàn bầu (monochord, pitch bends; phrases preferred), sáo trúc (bamboo flute), đàn tranh (16-string zither; glissandi + plucks), đàn nguyệt (moon lute), đàn nhị (two-string fiddle), trống đồng (Đông Sơn bronze drum; low hits), trống cái / trống chầu (big temple/festival drums; hits + rolls), cồng chiêng (Central Highlands gong ensemble; single strikes + ensemble ostinato), kèn bầu (Vietnamese oboe), sênh tiền (coin clappers), t'rưng (bamboo xylophone), mõ (wooden fish), phách (ca trù clapper), chuông chùa (temple bell).
2. Prefer isolated notes/phrases over full songs (we need to cut and re-pitch). Full tracks are fine if PD/CC0 and have clean solo passages; note timestamps of usable passages.
For every candidate collect: id, instrument/sound, what it is (solo note, phrase, loop, roll, hit…), duration, sample rate/format if shown, licence (exact name), required credit line, source page URL, direct file URL, quality notes (noise, reverb, clipping, how "Vietnamese" it actually sounds), which beats/cues in `beats.json` it fits (e.g. b02, b09c), score 1–5 (5 = clean, authentic, usable as-is).
Keep the best 1–3 per sound. **Download the kept files** (≤ 25 MB each, ≤ 300 MB total) into the downloads folder with names like `dan-bau_phrase_freesound-12345.wav`, and write a `LICENSES.tsv` next to them (file, licence, credit, source URL, date fetched).

## Where to search (in this order)
Freesound.org (search pages are public; read licence on each sound page; downloads need login → instead use the public preview MP3 URL only if HQ needs login, and mark it PREVIEW), Wikimedia Commons (category pages for Vietnamese musical instruments, audio files), Internet Archive (audio items with CC/PD licence), Pixabay sound effects/music, Openverse (openverse.org audio, filter commercial+modify), BBC Sound Effects is NOT allowed (non-commercial). Search in Vietnamese and English (e.g. "đàn bầu", "dan bau", "monochord Vietnam", "cồng chiêng", "gong ensemble Central Highlands", "t'rung", "dan tranh zither").

## Evidence rules
- Licence must be read on the file's own page; quote the licence line exactly. If the page doesn't state it, label UNVERIFIED and don't download.
- Label each row: VERIFIED (licence seen on source page, URL + date), PARTIAL, NOT FOUND. NOT FOUND is an acceptable answer for a sound with no free recording; then propose the nearest substitute (e.g. generic monochord, Chinese guzheng is NOT a substitute for đàn tranh unless labelled as such).

## Hard rules
1. No raw HTML/JSON dumps in terminal or files; extract fields by script.
2. UTF-8 everywhere; Python with encoding="utf-8". Avoid the dollar sign in shell text.
3. Use built-in websearch/webfetch, or Python fetch. About 8 searches per sound; at the budget, stop and label NOT FOUND.
4. Do not log in anywhere, do not create accounts, do not solve captchas.
5. Verify each downloaded file with ffprobe (duration, codec) and record it.

## Output
`sb-inst.md`: Method and limits; Candidate table (fields above); Kept files (path, ffprobe duration, licence, credit); Gaps + substitutes; Credits block ready to paste into a YouTube description; Sources.

## Done when
Every sound in your list has ≥1 kept file or a NOT FOUND row with a substitute; every kept file exists on disk, passes ffprobe, and has a licence line in LICENSES.tsv; no NC/ND licence anywhere. Re-read the file against these checks.

## Last action (mandatory)
hc send t1b3 "inst finished: N kept files, file sb-inst.md"
(N = real count; if partial, say so.)
