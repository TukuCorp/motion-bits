# sb-inst — Vietnamese traditional instrument recordings (free licence)

For the 60 s *Tưởng Giới* teaser score built overnight from `../beats.json` → `music`.
Date fetched / verified: **2026-12-08** (Asia/Ho_Chi_Minh).
Downloads: `C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio/inst/` (git-ignored), with `LICENSES.tsv` beside them.
**18 audio files kept, 22.9 MB total, every file ≤ 25 MB.** 9 are authentic Vietnamese recordings (2 of them PARTIAL, see below), 9 are clearly named `substitute-…` files for sounds with no authentic free recording found.

## Method and limits

- Cue source read first: `music.inst` (14 instrument groups; the combined “Mõ · phách · chuông” row was split into mõ, phách, chuông chùa), `music.motifs` A/B/C, `music.hits`, and per-beat `music.beats` weights/cues (b01–b12).
- Search order per brief: Freesound → Wikimedia Commons → Internet Archive → Pixabay → Openverse (used as an index into Freesound/Commons; every kept licence was re-read on the file’s own page, not taken from Openverse).
- Search terms (Vietnamese + English, ≤ ~8 per sound): e.g. “đàn bầu / dan bau / Vietnamese monochord”, “sáo trúc / Vietnamese bamboo flute”, “đàn tranh / dan tranh zither”, “đàn nguyệt / dan kim / moon lute”, “đàn nhị / dan co / two-string fiddle”, “trống đồng / Dong Son bronze drum”, “trống chầu / trong chau / Vietnamese pagoda drum”, “cồng chiêng / Tay Nguyen gongs / Central Highlands gong”, “kèn bầu / Vietnamese oboe”, “sênh tiền / sinh tien coin clapper”, “t'rung / bamboo xylophone Vietnam”, “mõ / wooden fish”, “phách / ca tru clapper”, “chuông chùa / Cao Dai temple bell”, plus substitute terms (erhu, yueqin/ruan, suona/oboe, guzheng, shakuhachi, wooden fish/mokugyo, big drum).
- Evidence: a script fetched each Freesound sound page, extracted the licence line and the public preview URL from the page HTML (no raw HTML/JSON saved), rejected anything Noncommercial/No-Derivatives, then downloaded. Commons licence lines were read on the Commons file pages. Exact licence lines are in `LICENSES.tsv`.
- Freesound originals need login, so kept Freesound files are the **public HQ preview MP3s** and are marked **PREVIEW** in the kept-files table. Original format/sample rate (from the sound page) is given in the candidate table. Commons files are the original files.
- No login, no account creation, no captcha solving, BBC Sound Effects not used. No CC-BY-NC, CC-BY-ND, “personal use only”, unknown-licence or YouTube-rip file was downloaded.
- Quality was assessed from the uploader’s page description (recorder, date, setting) plus measured level (`ffmpeg volumedetect`: max/mean volume) and 0.5 s RMS windows / silence points — **not by listening**. Two identity calls are therefore flagged PARTIAL (molinsky files, identified from uploader tags only).
- Status labels: **VERIFIED** = licence read on the source page (URL + 2026-12-08) and the recording is what the page says it is; **PARTIAL** = licence verified but either instrument identity is inferred, or the file is a Vietnamese recording of a related-but-different instrument/context; **NOT FOUND** = no authentic free-licence recording found after the searches above (a labelled substitute may still be kept).
- Internet Archive hits for these terms were overwhelmingly uploads with no licence stated in item metadata (e.g. “Các Nhạc Cụ Dân Tộc Việt Nam”, `archive.org/details/cac-nhac-cu-dan-toc-viet-nam-2-ban-nhac-hieu-do-kien-cuong`) — labelled UNVERIFIED and not downloaded, per the brief. Pixabay results for Vietnamese/gong/flute sounds were mostly `freesound_community` repacks of Freesound originals (Pixabay Content License page line: “Free for use under the Pixabay Content License”); the Freesound originals were preferred and kept instead, so **no Pixabay file is kept**.

## Candidate table

Score 1–5: 5 = clean, authentic, usable as-is. For `substitute-…` rows the score is usability **as a labelled placeholder only**; authenticity is “no” in the What column. “Kept” = downloaded to the downloads folder. Durations/sample rates are the source-page values for Freesound originals; exact downloaded-file values are in the kept-files table.

### Đàn bầu — monochord, pitch bends (motif A/B; b02, b08, b09c, b10, b11)

| Id | What | Dur. / format | Licence (exact, on source page) + credit | Source page → direct file | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| I01 KEPT | Full solo composition “Len ngan”, real đàn bầu performance | 3:48 / Ogg Vorbis 57 kbps | “This file is licensed under the Creative Commons Attribution 3.0 Unported license.” Credit: **Nguyen Thanh Tung** | commons.wikimedia.org/wiki/File:Len_ngan_-_Thanh_Tung.ogg → upload.wikimedia.org/wikipedia/commons/7/7f/Len_ngan_-_Thanh_Tung.ogg | Best authentic phrase source; cut phrases from 229 s. Downloaded file max volume 0.0 dB (hot/clipping risk), 64 kbps Vorbis — re-pitch/cut, soften peaks | b02, b09c, b10, b11 | 4 |
| I02 KEPT | Solo phrase recording, ZOOM stereo | 0:33 / WAV 48 kHz 24-bit (PREVIEW MP3 kept) | “Creative Commons 0 — You can copy, modify, distribute and perform the sound, even for commercial purposes, all without the need of asking permission to the author.” No credit required (molinsky) | freesound.org/people/molinsky/sounds/497060/ → cdn.freesound.org/previews/497/497060_729547-hq.mp3 | Page says only “Recording of some traditional vietnamese Intruments”; tags `bau, dan` support đàn bầu. Continuous playing, max −3.1 dB | b02, b10, b11 | 3 |
| I03 KEPT | Single-note samples from iPhone app “Đầu Bầu” (kept: 564449 “ĐànBầu02”) | 0:05 / WAV 44.1 kHz (PREVIEW kept) | Same CC0 line as I02. No credit required (SieuAmThanh) | freesound.org/people/SieuAmThanh/sounds/564449/ → cdn.freesound.org/previews/564/564449_7554526-hq.mp3 | App/phone notes, quiet (max −15.2 dB); useful isolated pitches/bends only | b02, b11 | 2 |
| I03b not kept | Sibling notes 564447 (3.5 s), 564448 (4.6 s), 564450 (3.8 s), 564451 (3.6 s), 564452 (3.9 s), same pack/CC0 | — | CC0 as above | freesound.org/people/SieuAmThanh/sounds/564450/ (and siblings) | Redundant with I03; listed so the overnight agent knows more single notes exist at the same CC0 terms | b02, b11 | 2 |

### Sáo trúc — bamboo flute (motif B; b02, b06, b08, b09c)

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| I04 KEPT | Distant traditional Vietnamese flute through a neighbour’s house at night, insects | 0:46 / MP3 192 kbps 44.1 kHz (PREVIEW kept) | “Attribution 4.0 — You are free to share (to copy, distribute and transmit) and to remix (to adapt and modify) as long as you credit the author of the sound.” Credit: **kevp888 or Kevin Luce, and www.freesound.org** (wording on page) | freesound.org/people/kevp888/sounds/578505/ → cdn.freesound.org/previews/578/578505_9034501-hq.mp3 | Authentic but very quiet/distant: max −32.8 dB, 0.5 s RMS mostly −62…−56 dB, insect bed throughout; needs large gain + insect masking. Page says “Traditional Vietnamese flute”, not named sáo trúc | b02, b06, b08, b09c | 2 |
| S01 KEPT substitute | Shakuhachi (Japanese bamboo flute) solo, close recording | 0:13 / WAV 48 kHz 24-bit (PREVIEW kept) | CC0 line as I02. No credit required (synthtodd) | freesound.org/people/synthtodd/sounds/588270/ → cdn.freesound.org/previews/588/588270_9578513-hq.mp3 | Clean breathy bamboo-flute phrases (max −3.3 dB) — placeholder timbre only, end-blown Japanese flute ≠ transverse sáo trúc | b06, b09c | 3* |

### Đàn tranh — 16-string zither (b02 flat, b03, b06 flat, b09b, b09c, b11 flat)

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| I05 KEPT | Tuning of a Vietnamese đàn tranh, Hội An, lo-fi microcassette 2003 | 0:33 / WAV 48 kHz 24-bit mono (PREVIEW kept) | CC0 line as I02. No credit required (TRP) | freesound.org/people/TRP/sounds/574668/ → cdn.freesound.org/previews/574/574668_97550-hq.mp3 | No melodic performance — tuning plucks only; mono cassette hiss, hot (max −0.3 dB). Usable as pluck/glissando colour, not as a phrase source | b03, b09b | 3 |
| — not kept | Chinese guzheng solo, CC0, 85 s (Openverse hit `guzheng solo`, neolein 472707) | 1:25 | CC0 (Openverse index; page not downloaded) | freesound.org/people/neolein/sounds/472707/ | Per brief, guzheng is **not** a đàn-tranh substitute unless labelled as such; not kept because I05 is authentic (if the score needs clean glissandi, this is the labelled-substitute candidate) | b09b | — |

No authentic đàn-tranh **performance** (melodic phrases/glissandi) with a free licence was found; I05 is tuning only.

### Đàn nguyệt — moon lute (motif A bright; b08, also b03 flat) — authentic NOT FOUND

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| S02 KEPT substitute | Yueqin (Chinese moon lute, the nguyệt/rùan family instrument) played by a Beijing Opera student in class; teacher sings and marks the beat throughout | 1:10 / WAV 44.1 kHz (PREVIEW kept) | Attribution 4.0 line as I04. Credit: **xserra** | freesound.org/people/xserra/sounds/320220/ → cdn.freesound.org/previews/320/320220_43-hq.mp3 | Real moon-lute technique/ostinato patterns, but voice + beat-marking are baked in; extract short instrumental bursts only. **Substitute, not đàn nguyệt** | b08 (temp) | 3* |

### Đàn nhị — two-string fiddle (b04 grief/tension)

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| I06 KEPT PARTIAL | Solo bowed-string recording, “Vietnamese Instruments” pack | 1:00 / WAV 48 kHz 24-bit (PREVIEW kept) | CC0 line as I02. No credit required (molinsky) | freesound.org/people/molinsky/sounds/497058/ → cdn.freesound.org/previews/497/497058_729547-hq.mp3 | Page description is generic; tags `violin, vietnam, strings` in a Vietnamese-instruments pack suggest đàn nhị/đàn cò, **not named on the page — identity unconfirmed**. Clean level (max −0.7 dB). Listen-check before relying on it as đàn nhị | b04 | 2 |
| I06b not kept | Sibling ZOOM0004, same pack/tags | 2:10 / WAV (PREVIEW available) | CC0 | freesound.org/people/molinsky/sounds/497059/ | Longer duplicate of the same uncertain identification; not kept to limit files | b04 | 2 |
| S03 KEPT substitute | Erhu phrase, practice-session sample, Hong Kong | 0:33 / Ogg 96 kbps (PREVIEW kept) | CC0 line as I02. No credit required (irzirgpznj) | freesound.org/people/irzirgpznj/sounds/477169/ → cdn.freesound.org/previews/477/477169_10194539-hq.mp3 | Clean melodic 2-string fiddle lines (max −3.6 dB). Đàn nhị is erhu-family/construction-close, but this is a Chinese erhu — labelled substitute. (Candidate not kept: Lenguaverde street erhu 423496, CC0, 1:20 — traffic noise + spoken thanks at end) | b04 (temp) | 3* |

### Trống đồng — Đông Sơn bronze drum (b06, b09a/b, b09c, b12 hit at 55.5 s) — authentic NOT FOUND

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| S04 KEPT substitute | Single big-drum hit | 0:02 / WAV 44.1 kHz 32-bit (PREVIEW kept) | CC0 line as I02. No credit required (robertmcdonald) | freesound.org/people/robertmcdonald/sounds/139507/ → cdn.freesound.org/previews/139/139507_2481923-hq.mp3 | Clean low boom (max −3.7 dB) for the b12 title hit; **no bronze-drum metallic resonance** — layer with I08 gong tail if needed. (Candidate not kept: Commons “Gong55.ogg”, CC0 edited gong loop) | b12 (temp), b06 pulse temp | 2* |

### Trống cái / trống chầu — big temple/festival drums (b01 hit, b07, b09a)

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| I07 KEPT | Asian drum sequence played by a monk in a Vietnamese pagoda, Boss Micro-BR, Oct 2008 | 0:45 / MP3 192 kbps (PREVIEW kept) | Attribution 4.0 line as I04. Credit: **kevp888 or Kevin Luce, and www.freesound.org** | freesound.org/people/kevp888/sounds/578508/ → cdn.freesound.org/previews/578/578508_9034501-hq.mp3 | Authentic Vietnamese pagoda drums; quiet room tone 0–4.5 s, drums from ≈4.5 s to ≈44 s (RMS ≈ −19 dB). Lo-fi recorder, hot peaks (max −0.7 dB) | b01 hit, b07, b09a | 4 |
| I07b not kept | kevp888 BR_073_VN_pagoda: monk tapping small drum + gong, people walking, street sounds | 0:49 / MP3 (PREVIEW available) | CC BY 4.0 (page read) | freesound.org/people/kevp888/sounds/440719/ | Candidate for trống/gong taps; not kept — noisier ambience, cleaner takes I07/I08 kept instead | b04, b07 | 2 |

### Cồng chiêng — Central Highlands gong ensemble (b06 swell, b09b ostinato, b09c, b10 strike, b12) — Highlands ensemble NOT FOUND

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| I08 KEPT PARTIAL | Gong struck 4 times in a Vietnamese pagoda, monk chanting in background, Boss Micro-BR 2008 | 0:28 / MP3 192 kbps (PREVIEW kept) | Attribution 4.0 line as I04. Credit: **kevp888 or Kevin Luce, and www.freesound.org** | freesound.org/people/kevp888/sounds/578506/ → cdn.freesound.org/previews/578/578506_9034501-hq.mp3 | Authentic Vietnamese gong strikes (RMS windows ≈0 s, ≈2.5 s, ≈5 s, ≈7.5 s, tail decaying to ≈18 s) — usable single strikes/swell; **not** a Central Highlands cồng-chiêng ensemble/ostinato, and chant is baked in low. No free-licence Highlands ensemble recording found (Openverse “Tay Nguyen gong” / “Central Highlands gong”: 0 results) | b06 swell, b10 strike, b12 tail, b09c | 3 |

### Kèn bầu — Vietnamese oboe (b01 cry, b07, b09a) — authentic NOT FOUND

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| S05 KEPT substitute | Western oboe slow improvisation (Marigaux oboe, Rome; reverb added) | 0:30 / WAV 44.1 kHz (PREVIEW kept) | CC0 line as I02. No credit required (piermic) | freesound.org/people/piermic/sounds/323041/ → cdn.freesound.org/previews/323/323041_3874114-hq.mp3 | Double-reed intonation/phrasing placeholder only (max −2.6 dB); timbre is wrong — kèn bầu/suona-class conical double reed is far louder/nasaler. No suona or kèn bầu free recording found in searches (“suona solo”: 0 on Openverse) | b01 (temp), b07 (temp) | 2* |

### Sênh tiền — coin clappers (motif C; b05 riser, b07) — authentic NOT FOUND

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| S06 KEPT substitute | Assorted coins being dropped/clattering, Zoom H1 | 0:24 / WAV 44.1 kHz (PREVIEW kept) | CC0 line as I02. No credit required (TheWoodlandNomad) | freesound.org/people/TheWoodlandNomad/sounds/363090/ → cdn.freesound.org/previews/363/363090_6612464-hq.mp3 | Many distinct coin impacts (silence/RMS events every ≈1 s) — cut into an accelerating jingle for b05; **not** the sênh tiền clapper+rasp+jingle technique, and drops (not rhythmic clapper strokes) | b05, b07 (temp) | 2* |

### T'rưng — bamboo xylophone (b05 flat, b08 sparkle, b10 flat) — authentic NOT FOUND

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| S07 KEPT substitute | Balinese gamelan xylophone duo tune (“two lovely old guys playing the gamelan xylophone in Bali”, PMD660) | 2:44 / Ogg Vorbis 245 kbps | “This file is made available under the Creative Commons CC0 1.0 Universal Public Domain Dedication.” No credit required (thedialogueproject, via Freesound 48265) | commons.wikimedia.org/wiki/File:Bali_xylophone.ogg → upload.wikimedia.org/wikipedia/commons/1/1f/Bali_xylophone.ogg | Bright struck-bar xylophone notes to cut/re-pitch for sparkle (quiet: max −11.5 dB, room air). **Substitute — Balinese gamelan, not t'rưng.** (Candidates not kept: bamboo-xylophone CC0 paulotantastico 531710, 2:21; Bunker Samples “Dan T'rung” is a paid Kontakt library — rejected, paid) | b08, b10 (temp) | 3* |

### Mõ — wooden fish (b07)

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| S08 KEPT substitute | Single mokugyo (Japanese wooden-fish temple block) hit, studio recording | 0:02 / WAV 44.1 kHz 24-bit (PREVIEW kept) | CC0 line as I02. No credit required (jonopodmore) | freesound.org/people/jonopodmore/sounds/607215/ → cdn.freesound.org/previews/607/607215_541139-hq.mp3 | Clean isolated clack (max −0.3 dB, silence at 0.11 s and after hit) — functionally the same wooden-fish timbre as mõ; Japanese mokugyo, not a Vietnamese mõ recording. (Vietnamese pagoda woodblock also audible inside kevp888 chanting recordings — voice-lane material, not isolated here) | b07 (temp) | 4* |

### Phách — ca trù clapper (b03 ticks)

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| S09 KEPT substitute | Wooden sticks hitting each other, dull wood clacks | 0:24 / WAV 48 kHz 16-bit (PREVIEW kept) | CC0 line as I02. No credit required (worthahep88) | freesound.org/people/worthahep88/sounds/319217/ → cdn.freesound.org/previews/319/319217_3443504-hq.mp3 | Repeated clean stick clacks (events ≈every 1–2 s) — cut to a clock pattern for b03; **not** a phách/ca-trù recording (Openverse “ca tru” / “phach vietnam”: 0 results) | b03 (temp) | 3* |

### Chuông chùa — temple bell (b04 hit at 13 s)

| Id | What | Dur. / format | Licence + credit | Source → direct | Quality notes | Beats | Score |
|---|---|---|---|---|---|---|---|
| I09 KEPT | Cao Dai temple bell + singing, lo-fi microcassette 2003, Hội An | 4:32 / FLAC 44.1 kHz 24-bit mono (PREVIEW MP3 kept) | CC0 line as I02. No credit required (TRP) | freesound.org/people/TRP/sounds/574663/ → cdn.freesound.org/previews/574/574663_97550-hq.mp3 | Long field recording with voices/singing baked in (voice-lane overlap — extract bell-only moments). Loud events in first 70 s at ≈1 s, ≈19 s, ≈22–25 s, ≈49 s, ≈53.5 s, ≈57.5 s, ≈61.5–62 s, ≈66 s (0.5 s RMS); cassette hiss, max −4.2 dB | b04 (13 s hit), b10 tail | 3 |

## Kept files

All in `C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio/inst/`. Freesound files are public HQ **PREVIEW** MP3s (original WAV/FLAC downloads need login). Durations/codecs/sample rates below are measured on the downloaded files with ffprobe (`ffprobe -show_format -show_streams`); “vol max” is `ffmpeg volumedetect` max_volume.

| File | ffprobe duration | Codec / sample rate / channels | Licence | Credit required |
|---|---|---|---|---|
| dan-bau_len-ngan_thanh-tung.ogg | 229.14 s | vorbis / 44100 Hz / 2 | CC BY 3.0 | Nguyen Thanh Tung |
| dan-bau_phrase_molinsky-497060.mp3 (PREVIEW) | 33.16 s | mp3 / 48000 Hz / 2 | CC0 1.0 | none |
| dan-bau_note_sieuamthanh-564449.mp3 (PREVIEW) | 5.19 s | mp3 / 44100 Hz / 2 | CC0 1.0 | none |
| sao-truc_flute-night_kevp888-578505.mp3 (PREVIEW) | 45.52 s | mp3 / 44100 Hz / 2 | CC BY 4.0 | kevp888 or Kevin Luce, and www.freesound.org |
| dan-tranh_tuning_trp-574668.mp3 (PREVIEW) | 32.88 s | mp3 / 48000 Hz / 1 | CC0 1.0 | none |
| dan-nhi_violin_molinsky-497058.mp3 (PREVIEW) | 60.23 s | mp3 / 48000 Hz / 2 | CC0 1.0 | none |
| trong-cai_asian-drums_kevp888-578508.mp3 (PREVIEW) | 45.00 s | mp3 / 44100 Hz / 2 | CC BY 4.0 | kevp888 or Kevin Luce, and www.freesound.org |
| cong-chieng_gong-pagoda_kevp888-578506.mp3 (PREVIEW) | 27.51 s | mp3 / 44100 Hz / 2 | CC BY 4.0 | kevp888 or Kevin Luce, and www.freesound.org |
| chuong-chua_bell_trp-574663.mp3 (PREVIEW) | 272.40 s | mp3 / 44100 Hz / 1 | CC0 1.0 | none |
| substitute-dan-nguyet_yueqin_xserra-320220.mp3 (PREVIEW) | 69.55 s | mp3 / 44100 Hz / 2 | CC BY 4.0 | xserra |
| substitute-dan-nhi_erhu_irzirgpznj-477169.mp3 (PREVIEW) | 33.22 s | mp3 / 44100 Hz / 2 | CC0 1.0 | none |
| substitute-sao-truc_shakuhachi_synthtodd-588270.mp3 (PREVIEW) | 12.73 s | mp3 / 48000 Hz / 2 | CC0 1.0 | none |
| substitute-ken-bau_oboe_piermic-323041.mp3 (PREVIEW) | 30.00 s | mp3 / 44100 Hz / 2 | CC0 1.0 | none |
| substitute-senh-tien_coins_thewoodlandnomad-363090.mp3 (PREVIEW) | 24.42 s | mp3 / 44100 Hz / 2 | CC0 1.0 | none |
| substitute-trung_bali-xylophone_thedialogueproject.ogg | 164.17 s | vorbis / 44100 Hz / 2 | CC0 1.0 | none |
| substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3 (PREVIEW) | 2.00 s | mp3 / 44100 Hz / 2 | CC0 1.0 | none |
| substitute-mo_mokugyo_jonopodmore-607215.mp3 (PREVIEW) | 1.83 s | mp3 / 44100 Hz / 2 | CC0 1.0 | none |
| substitute-phach_stickclacks_worthahep88-319217.mp3 (PREVIEW) | 23.91 s | mp3 / 48000 Hz / 2 | CC0 1.0 | none |

`LICENSES.tsv` (same folder) has one row per file: file, licence (exact name + quoted licence line), credit, source URL, date fetched (2026-12-08).

## Gaps + substitutes

Authentic free-licence recordings genuinely not found (searched Freesound, Commons categories/API, Internet Archive, Pixabay, Openverse, in Vietnamese and English):

- **Đàn nguyệt — NOT FOUND.** Substitute kept: Chinese yueqin (S02). Nearest real fix: a CC0/PD đàn nguyệt/đàn kìm recording; a ruan is the same family but will read as Chinese opera in class texture.
- **Kèn bầu — NOT FOUND** (also no free suona/shawm found). Substitute kept: Western oboe (S05) — intonation placeholder only; do not present the timbre as kèn bầu. A suona/shehnai CC recording is the nearest acceptable substitute if one appears.
- **Sênh tiền — NOT FOUND.** Substitute kept: dropped coins (S06) for the b05 money-world jingle; the clapper+rasp action rhythm must be constructed by editing.
- **T'rưng — NOT FOUND free.** Substitute kept: Balinese gamelan xylophone (S07); a generic bamboo-xylophone CC0 file (paulotantastico 531710) is an alternative candidate. The well-known Bunker Samples T'rung library is paid — excluded.
- **Trống đồng — NOT FOUND** (no Đông Sơn bronze-drum audio on Commons/Freesound/Openverse; Commons category is photographs only). Substitute kept: generic big-drum hit (S04); layer/gong-tail (I08) for bronze resonance.
- **Phách — NOT FOUND; Mõ (isolated Vietnamese) — NOT FOUND.** Substitutes kept: stick clacks (S09) and mokugyo wooden fish (S08). Vietnamese pagoda woodblock exists inside kevp888’s chanting field recordings (e.g. BR_056-2_VN_MonkChanting, 12:03, CC BY 4.0, not kept — voice-lane material; coordinate with the `voice` lane if a truly Vietnamese mõ hit is wanted).
- **Cồng chiêng (Central Highlands ensemble) — NOT FOUND.** Partial kept: Vietnamese pagoda gong strikes (I08) for single strikes/swells; there is no free ensemble ostinato — b09b’s ostinato L/R idea will need constructed layers or a future licence-cleared session recording.
- **Đàn tranh performance — NOT FOUND** (tuning only, I05). Labelled-substitute candidate if clean glissandi are essential: Chinese guzheng CC0 (neolein 472707) — must be labelled guzheng, never “đàn tranh”.
- **Đàn nhị — PARTIAL.** Molinsky “violin”-tagged Vietnamese-pack recording kept (I06) but the page never names the instrument — **listen-check its identity before scoring b04 with it**; erhu substitute (S03) is kept as the safe musical fallback.
- **Sáo trúc — found but weak.** Only the distant night-flute field recording (I04, max −32.8 dB, insects) is authentic; clean transverse bamboo-flute phrases will likely need the shakuhachi placeholder (S01) or a future session recording.
- Internet Archive has many Vietnamese-music uploads for these instruments, but with no licence stated — none could be used for a public commercial/commercially-monetised YouTube video under the brief’s rules. If the production can obtain written permission, IA/YouTube performers are the obvious place to ask (permission, not ripping).

## Verification (re-read against “Done when”)

- Every sound has ≥1 kept file or a NOT FOUND row with a substitute: đàn bầu ×3, sáo trúc ×1 authentic + 1 substitute, đàn tranh ×1 (tuning), đàn nguyệt NOT FOUND + substitute, đàn nhị ×1 PARTIAL + 1 substitute, trống đồng NOT FOUND + substitute, trống cái/chầu ×1, cồng chiêng PARTIAL (pagoda gong) with Highlands ensemble NOT FOUND, kèn bầu NOT FOUND + substitute, sênh tiền NOT FOUND + substitute, t'rưng NOT FOUND + substitute, mõ NOT FOUND (isolated) + substitute, phách NOT FOUND + substitute, chuông chùa ×1. ✔
- Every kept file exists on disk, passes ffprobe (table above), and has a licence line in `LICENSES.tsv`. ✔ (18 audio files, 22.9 MB total; largest single file 5.9 MB.)
- No NC/ND licence anywhere among kept files (licences kept: CC0 1.0, CC BY 3.0, CC BY 4.0 only). ✔
- No file was written to `../site/`, `../panels/`, or the voice lane’s file. ✔

## Credits block (paste into a YouTube description)

Audio credits — Vietnamese traditional instruments (all licences allow commercial use and remixing):

```
Music sources (Vietnamese traditional instruments):

“Lên ngàn” (Len ngan) — đàn bầu composition by Nguyen Thanh Tung.
Licensed CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
Source: https://commons.wikimedia.org/wiki/File:Len_ngan_-_Thanh_Tung.ogg

“BR_041_VN_FluteInNight.mp3” by kevp888 (Kevin Luce), licensed CC BY 4.0:
https://creativecommons.org/licenses/by/4.0/
https://freesound.org/people/kevp888/sounds/578505/

“BR_056-1_VN_AsianDrums.mp3” by kevp888 (Kevin Luce), licensed CC BY 4.0:
https://creativecommons.org/licenses/by/4.0/
https://freesound.org/people/kevp888/sounds/578508/

“BR_049_VN_GongInPagoda.mp3” by kevp888 (Kevin Luce), licensed CC BY 4.0:
https://creativecommons.org/licenses/by/4.0/
https://freesound.org/people/kevp888/sounds/578506/

“NACTA-6.wav” (yueqin) by xserra, licensed CC BY 4.0:
https://creativecommons.org/licenses/by/4.0/
https://freesound.org/people/xserra/sounds/320220/

CC0 sources (no credit required, credited courtesy):
molinsky — https://freesound.org/people/molinsky/sounds/497060/
SieuAmThanh — https://freesound.org/people/SieuAmThanh/sounds/564449/
TRP — https://freesound.org/people/TRP/sounds/574668/ and https://freesound.org/people/TRP/sounds/574663/
irzirgpznj — https://freesound.org/people/irzirgpznj/sounds/477169/
synthtodd — https://freesound.org/people/synthtodd/sounds/588270/
piermic — https://freesound.org/people/piermic/sounds/323041/
TheWoodlandNomad — https://freesound.org/people/TheWoodlandNomad/sounds/363090/
thedialogueproject — https://commons.wikimedia.org/wiki/File:Bali_xylophone.ogg
robertmcdonald — https://freesound.org/people/robertmcdonald/sounds/139507/
jonopodmore — https://freesound.org/people/jonopodmore/sounds/607215/
worthahep88 — https://freesound.org/people/worthahep88/sounds/319217/
```

## Sources

- Cue sheet: `../beats.json` (`music.inst`, `music.motifs`, `music.hits`, `music.beats`).
- Freesound sound pages (licence lines read on each page, 2026-12-08): molinsky 497058/497059/497060 (pack 27942 “Vietnamese Instruments”); SieuAmThanh pack 31697 “Đàn Bầu” (564447–564452); kevp888 578505, 578506, 578508, 440719; TRP 574663, 574668; xserra 320220; irzirgpznj 477169; synthtodd 588270; piermic 323041; TheWoodlandNomad 363090; robertmcdonald 139507; jonopodmore 607215; worthahep88 319217; Lenguaverde 423496 (candidate, not kept).
- Wikimedia Commons file pages (licence lines read): `File:Len ngan - Thanh Tung.ogg` (CC BY 3.0, Nguyen Thanh Tung); `File:Bali xylophone.ogg` (CC0 1.0, thedialogueproject via Freesound 48265). Commons categories checked (Category:Đàn bầu, Đàn tranh, Đàn nguyệt, Đàn nhị — photographs only, no usable audio found there).
- Openverse audio API (index only; licences re-verified on source pages): queries listed under Method; notable zero-result queries: “sao truc vietnam”, “dan nguyet”, “bronze drum vietnam”, “dong son drum”, “Tay Nguyen gong”, “ken bau vietnam”, “suona solo”, “ca tru”, “phach vietnam”, “sinh tien”.
- Internet Archive advancedsearch (licence field absent on hits for these terms — UNVERIFIED, nothing downloaded).
- Pixabay sound-effects search (temple/gong/flute/Vietnam): results were `freesound_community` repacks; Pixabay Content License terms at https://pixabay.com/service/license-summary/ — no Pixabay file kept.
- Paid/out-of-scope deliberately not used: Bunker Samples “Dan T'rung” (paid Kontakt library); BBC Sound Effects (non-commercial); Smithsonian Folkways “T'rung Music” (commercial release, no free licence).
