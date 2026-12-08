# Voice + sound effects — Tưởng Giới teaser (sb-voice)

Date fetched: 2026-12-08 (Asia/Ho_Chi_Minh). Cue sheet: `../beats.json` → `music` (`hits`, `motifs`, `beats`).
Downloads folder: `C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio/voice/` (20 files, 17,811,927 bytes total, each ≤25 MB).
Licence ledger: `LICENSES.tsv` in that folder (file, licence, credit, source URL, date fetched, ffprobe duration/codec/sample-rate, kind).

## Method and limits

- Search order followed: Freesound.org first (licence read on each sound page; original WAV/AIFF download needs a Freesound login, so the public HQ preview MP3 was taken and every such file is marked **PREVIEW** — re-download originals from the source pages if a lossless master is wanted), then Wikimedia Commons, Internet Archive, Pixabay, Openverse (Openverse/Freesound index used for discovery, licence always re-read on the source page). BBC Sound Effects not used (non-commercial).
- Tools: built-in websearch/webfetch plus Python (`urllib`, UTF-8) scripts extracting fields from pages/APIs (Openverse audio API, Wikimedia Commons API, Internet Archive advancedsearch, Freesound page scrape). No raw HTML/JSON dumps kept in this report. No logins, no accounts, no captchas solved.
- Licence rule: a file was kept only if its own page states CC0 / Public Domain / CC-BY / Pixabay licence allowing commercial use + modification, quoted exactly below. NC/ND and unverified items were rejected even when the sound itself was ideal (see rejected rows).
- Vietnamese searches run, among others: "Vietnamese lullaby", "hat ru", "ru con", "quan ho singing", "cheo theatre", "Vietnamese chant"; English equivalents ("elderly woman singing", "woman humming lullaby", "monk chant", "war chant", "chain whip", "reverse whoosh", "incense night ambience", "phoenix wing flap" via "large bird wing flutter", etc.), roughly 4–8 queries per sound before stopping.
- Quality assessment limit: no human audition pass was possible in this lane. Scores and notes come from source-page specs/descriptions, tags, licences, ffprobe durations/sample rates, and ffmpeg `volumedetect` mean/max levels per kept file (listed in Kept files). **The overnight mixer must audition every file before use** — especially the two singing substitutes (unknown melodies/words) and the 1928 Commons recording (intelligibility/noise).
- Pixabay limit: Pixabay pages returned HTTP 403 to scripted fetches, so no Pixabay file could licence-verify + download in this lane (one Pixabay candidate is listed PARTIAL below). The same "mother singing" recording exists on Freesound CC0 and was kept from there instead.

## Verdict per required sound

| # | Sound sought | Result | Kept |
|---|---|---|---|
| V1 | Vietnamese lullaby / hát ru, older woman, solo dry (grandmother) | **NOT FOUND** (authentic); generic substitutes kept, labelled GENERIC | 3 substitutes |
| V2 | Wordless chant / choir hits ("Hự!"/"Hò!") + epic choir pad (VN chèo/quan họ/hò preferred) | **PARTIAL** — clean VN chant NOT FOUND; one authentic VN theatre recording (1928, noisy) + generic chants kept, labelled | 4 |
| S1 | Reverse whoosh / wind riser | VERIFIED | 1 |
| S2 | Coins pouring / coin rattle | VERIFIED | 2 |
| S3 | Chain whip / chain crack | VERIFIED | 1 |
| S4 | Ceramic plate shatter | VERIFIED | 1 |
| S5 | Incense / room tone at night | **PARTIAL** — true incense foley NOT FOUND; night room-tone substitute kept | 1 |
| S6 | Mist / wind ambience | VERIFIED | 1 |
| S7 | Crowd / bandit shouts (no language or Vietnamese) | VERIFIED (generic/wordless) | 2 |
| S8 | Fire crackle | VERIFIED | 1 |
| S9 | Phoenix wing flap | VERIFIED | 1 |
| S10 | Big sub boom / cinematic impact | VERIFIED | 1 |
| S11 | Magic shimmer | VERIFIED | 1 |

Kept total: **20 files** (19 Freesound PREVIEW MP3 + 1 Wikimedia Commons original OGG).

## Candidate table — voices

Licence lines are quoted from each file's own page (Freesound page scrape, 2026-12-08). CC0 line on every Freesound CC0 page reads, in full: "Creative Commons 0 — You can copy, modify, distribute and perform the sound, even for commercial purposes, all without the need of asking permission to the author." Where that exact text applies it is shortened to "Creative Commons 0 (+ standard CC0 sentence)".

| ID | What it is | Dur | SR/format (source) | Licence (exact) | Required credit | Beats fit | Score/5 | Status |
|---|---|---|---|---|---|---|---|---|
| 816688 Pennywind "woman humming" | Solo woman humming, wordless, recorded in her room (dry) | 40.96 s | 44.1 kHz WAV stereo | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b02 hum, b11 last phrase (timbre/phrasing reference) | 3 as GENERIC substitute (not older, not Vietnamese) | KEPT (substitute) |
| 371307 Iamgiorgio "C5_mother singing.mp3" | Mother singing to her baby, short phrase | 11.43 s | 44.1 kHz MP3 stereo | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b02 tender phrase | 3 as GENERIC substitute (quiet, max −21.6 dB; words/melody must be auditioned) | KEPT (substitute) |
| 405202 drotzruhn "byssanlull.wav" | Swedish lullaby "Byssan lull" hummed by female voice (wordless hum) | 57.24 s | 48 kHz WAV mono | Attribution 4.0 — "You are free to share (to copy, distribute and transmit) and to remix (to adapt and modify) as long as you credit the author of the sound." | byssanlull.wav by drotzruhn (CC BY 4.0), Freesound 405202 | b02/b11 only as vocal-timbre reference; Swedish tune is recognisable — do NOT present as Vietnamese | 3 | KEPT (substitute, CC-BY) |
| 161967 qubodup "'To War!' Assault Drill Sergeant Shout" | Single male shout, English words "To war!" | 2.19 s | 44.1 kHz WAV | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b01 hit 3.6 s ("Hự!"), b09a leap 34 s ("Hò!") — chop the vowel, avoid the intelligible English tail | 3 (clean, word risk) | KEPT (GENERIC) |
| 161340 qubodup "US Military Soldier Shouting 'Whoo!'" | Single male "Whoo!" shout | 0.75 s | 44.1 kHz WAV | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b01/b09a alt accent | 3 | Candidate, not kept (kept 161967 instead) |
| 319254 adharca "High chant.wav" | Short **non-verbal** chant phrase, high male voice, phone mic | 8.30 s | 16 kHz WAV mono | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b01 chant hit layer, b09a "Hò!" | 3 (wordless = lyric-safe; thin 16 kHz phone sound) | KEPT (GENERIC) |
| 383167 mycompasstv "Buddhist Monk Chant / prayer, China" | Buddhist monks chanting/prayer, China (field recording) | 173.68 s | 44.1 kHz WAV | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b09c choir-peak pad (trim), b10 sacred drone low | 3 (authentic Asian chant, NOT Vietnamese; sutra words — audition) | KEPT (GENERIC-Asian) |
| Commons "Xử án Bàng Quí Phi (c. 1928).ogg" | Traditional Vietnamese **cải lương** theatre recording, Phước Cương troupe, Bekarecord B 20107, c.1928 (3 min 13 s) | 192.65 s | Ogg Vorbis 136 kbps (Commons) | Public domain — "This file is in the public domain, because it is a recording based on a folkloric or traditional musical composition which has fallen out of copyright and any recording rights to this version have expired." | None legally; credit line in Credits block | b02/b09a/b09c reference + short sampled phrase only (1928 shellac noise, sung/spoken Vietnamese theatre words) | 2 as-is (authenticity high, quality low) | KEPT (AUTHENTIC VN, noisy) |
| 508082 heroman "thai lullaby.wav" | Thai lullaby, solo | 37.16 s | 44.1 kHz WAV mono | Attribution NonCommercial 4.0 (page: "do not use the sound for commercial purposes") | — | — | — | **REJECTED — CC-BY-NC** |
| Pixabay 80947 "C5_mother singing" (freesound_community) | Same mother-singing recording as 371307, rehosted on Pixabay | ~11 s | MP3 | Pixabay Content License (page unreachable here, HTTP 403) | None under Pixabay licence | b02 | 3 | PARTIAL — not downloaded; use Freesound CC0 original 371307 instead |
| AudioAZ "Ru bé ngủ ngoan", "Ông trăng ru bé" | Vietnamese-titled lullabies listed as "AudioAZ AI · CC0" | — | — | CC0 claimed by aggregator | — | — | — | **REJECTED — AI-generated**, out of scope per brief |
| Archive.org "Chants Et Danses Des Montagnards Du Viet-Nam" (lp_chants-et-danses-des-montagnards-du-viet-n_unknown-artist) | LP of Montagnard (Central Highlands) chants/dances, Vietnam | — | — | No licence stated in item metadata found | — | would fit V2 | — | **REJECTED — UNVERIFIED licence** (do not download) |

Source pages (voices): 816688 https://freesound.org/people/Pennywind/sounds/816688/ · 371307 https://freesound.org/people/Iamgiorgio/sounds/371307/ · 405202 https://freesound.org/people/drotzruhn/sounds/405202/ · 161967 https://freesound.org/people/qubodup/sounds/161967/ · 161340 https://freesound.org/people/qubodup/sounds/161340/ · 319254 https://freesound.org/people/adharca/sounds/319254/ · 383167 https://freesound.org/people/mycompasstv/sounds/383167/ · Commons https://commons.wikimedia.org/wiki/File:X%E1%BB%AD_%C3%A1n_B%C3%A0ng_Qu%C3%AD_Phi_(c._1928).ogg · 508082 https://freesound.org/people/heroman/sounds/508082/ · Pixabay https://pixabay.com/sound-effects/c5-mother-singing-80947/
Direct files are the `cdn.freesound.org/previews/<id path>-hq.mp3` URLs in LICENSES.tsv / Kept files (Commons: upload.wikimedia.org original OGG).

Words sung (lyric risk):
- 816688: wordless humming (no words). 405202: hummed Swedish lullaby (no sung words, recognisable Swedish tune). 371307: singing to a baby — words not documented on page; audition before use.
- 161967: English "To war!" — do not leave the intelligible phrase in the mix. 319254: explicitly non-verbal. 383167: Chinese Buddhist chant text (foreign sutra) — treat as texture under score, audition. Commons 1928: Vietnamese cải lương performance text (dialogue/song) — sample a phrase only after listening; no clean transfer of lyrics into titles/credits.

## Candidate table — sound effects

| ID | Sound / what it is | Dur | SR/format (source) | Licence (exact) | Required credit | Beats fit (cue time) | Score/5 | Status |
|---|---|---|---|---|---|---|---|---|
| 877966 Qvantor "Reverse Swell 2.5s" | Synthesized reverse swell (reversed-cymbal swell cut at peak), riser into a hit/drop | 3.34 s | 48 kHz WAV stereo | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b05 riser→drop (17–21 s), pack 46647 states CC0 | 4 (clean synth, not wind-recorded) | KEPT |
| 877974 Qvantor "Riser Noise Pulse 4s" | Pulsing white-noise riser | 6.44 s | 48 kHz WAV | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b05 alt riser | 4 | Candidate, not kept |
| 363089 TheWoodlandNomad "Coins Being Poured" | Pouring lots of coins from a jar onto carpet (Zoom H1) | 8.67 s | 44.1 kHz WAV stereo | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b05 coin torrent (21 s drop), b07 money cart | 5 (exact action, clean) | KEPT |
| 336567 Anthousai "coins 04.wav" | Short coin handling/jingle | 1.25 s | 96 kHz WAV | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b05 (21 s "coins land"), b07 sênh-tiền-style rattle bed | 4 (quiet, max −7.3 dB) | KEPT |
| 456897 mycompasstv "whip crack with chain" | Man whip-cracking a large chain in a Beijing park; early-morning traffic/ambience in background | 15.22 s | 48 kHz AIFF stereo | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b07 chain crack (27.4 s) — trim single cracks, watch traffic bed + 0.0 dB peaks | 3 | KEPT |
| 565642 jc.sg "Plate Break 1.wav" | Ceramic plate breaking | 2.20 s | 44.1 kHz WAV | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b04 plate shatter (15.2 s) | 4 | KEPT |
| 233606 abstraktgeneriert "Breaking Glass #2.wav" | Breaking glass/bowl/plate (tagged ceramic, plate) | 2.00 s | 44.1 kHz WAV | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b04 alt | 3 (glass-leaning) | Candidate, not kept |
| 175020 sengjinn "AMBIENCE NIGHT FIELD CRICKET 01.wav" | Crickets chirping around midnight, steady bed | 60.43 s | 48 kHz WAV stereo | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b02/b04 night bed (under net/altar scenes) | 4 (clean; outdoor crickets, very quiet max −29.4 dB — gain up; no incense crackle) | KEPT (room-tone substitute) |
| 530908 Nox_Sound "Ambiance_Wind_Forest_Trees_Loop_01.wav" | Wind in forest/trees, seamless loop | 41.04 s | 48 kHz WAV stereo | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b06 misty riverbank, b12 title landscape | 4 (clean loop; quiet max −20.9 dB) | KEPT |
| 384401 FillMat "Crowd/Mob/Riot Noise (Voices Only)" | 14 people shouting/chattering, voices only (stage project "HENRY VI") | 139.31 s | 44.1 kHz (Openverse) | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b07 bandits, b09a clash — chop short shouts; English stage voices may be intelligible in long stretches | 3 | KEPT |
| 563011 florianreichelt "People screaming in agony when charging into battle" | Group battle screams (wordless) | 18.49 s | 48 kHz | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b07 ambush, b09a leap | 3 (intense; wordless = lyric-safe) | KEPT |
| 181563 kingsrow "Fire Crackling 01.wav" | Fire crackle bed | 34.21 s | 44.1 kHz WAV | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b04 altar candles/incense bed (low), b02 lamp, b08 lantern flicker bed | 4 | KEPT |
| 651753 anebulafont "Large bird wing flutter.wav" | Large bird wings fluttering | 4.47 s | 48 kHz WAV | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b09c phoenix wing spread/sweep (41–45 s) | 4 (quiet max −11.6 dB; layer ×2 for phoenix scale) | KEPT |
| 879258 Qvantor "Cinematic Boom" | Synthesized cinematic sub boom (pack 46705, CC0) | 6.08 s | 48 kHz WAV stereo | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b12 title boom (55.5 s), b01 opening hit, b09c peak | 4 (clean synth boom, peaks −4.2 dB) | KEPT |
| 563018 EminYILDIRIM "Cinematic Boom Impact" | Recorded/designed cinematic boom impact | 7.44 s | 44.1 kHz WAV | Attribution (CC BY 4.0 per Openverse record) | Cinematic Boom Impact by EminYILDIRIM, Freesound 563018 | b12 alt (recorded, less synth-clean than Qvantor) | 4 | Candidate, not kept (kept CC0 boom instead) |
| 521885 opticaillusions "Glittery Glissando.wav" | Magic glitter/shimmer glissando (chimes) | 8.17 s | 44.1 kHz WAV | Creative Commons 0 (+ CC0 sentence) | None (CC0) | b08 Hằng appears/t'rưng sparkle, b10 light circle opens | 4 | KEPT |

Source pages (SFX): 877966 https://freesound.org/people/Qvantor/sounds/877966/ · 877974 https://freesound.org/people/Qvantor/sounds/877974/ · 363089 https://freesound.org/people/TheWoodlandNomad/sounds/363089/ · 336567 https://freesound.org/people/Anthousai/sounds/336567/ · 456897 https://freesound.org/people/mycompasstv/sounds/456897/ · 565642 https://freesound.org/people/jc.sg/sounds/565642/ · 233606 https://freesound.org/people/abstraktgeneriert/sounds/233606/ · 175020 https://freesound.org/people/sengjinn/sounds/175020/ · 530908 https://freesound.org/people/Nox_Sound/sounds/530908/ · 384401 https://freesound.org/people/FillMat/sounds/384401/ · 563011 https://freesound.org/people/florianreichelt/sounds/563011/ · 181563 https://freesound.org/people/kingsrow/sounds/181563/ · 651753 https://freesound.org/people/anebulafont/sounds/651753/ · 879258 https://freesound.org/people/Qvantor/sounds/879258/ · 563018 https://freesound.org/people/EminYILDIRIM/sounds/563018/ · 521885 https://freesound.org/people/opticaillusions/sounds/521885/
Direct files: HQ preview MP3 URLs in LICENSES.tsv (pattern `https://cdn.freesound.org/previews/<first-3-digits>/<id>_<userid>-hq.mp3`).

Rejected also (discovery only): Robinhood76 monastery chant CC-BY-**NC** 4.0 (66285) and Chipfork chant remix CC-BY-NC — NC, not downloaded. Falsalama Tibetan chant "Sampling+" licence — not in the brief's accepted list, not downloaded. BBC Sound Effects — non-commercial, not searched-as-source.

## Kept files

Folder: `C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio/voice/` — durations/codecs from ffprobe (mp3 priviews decode at the MP3 sample rate shown; source-page SR in candidate table). Levels = ffmpeg volumedetect max (mean).

| File | ffprobe dur | Codec/SR | Licence | Credit |
|---|---|---|---|---|
| voice_woman-humming_pennywind_freesound-816688.mp3 | 40.960 s | mp3 44100 Hz | Creative Commons 0 | none req. (courtesy: Pennywind) — max −7.4 dB |
| voice_mother-singing_iamgiorgio_freesound-371307.mp3 | 11.430 s | mp3 44100 Hz | Creative Commons 0 | none req. — max −21.6 dB (quiet) |
| voice_byssanlull-hummed_drotzruhn_freesound-405202.mp3 | 57.237 s | mp3 48000 Hz | Attribution 4.0 (CC BY 4.0) | **byssanlull.wav by drotzruhn (CC BY 4.0), Freesound 405202** |
| voice_to-war-shout_qubodup_freesound-161967.mp3 | 2.190 s | mp3 44100 Hz | Creative Commons 0 | none req. (courtesy: qubodup) |
| voice_high-chant_adharca_freesound-319254.mp3 | 8.297 s | mp3 16000 Hz | Creative Commons 0 | none req. (courtesy: adharca) |
| voice_buddhist-monk-chant_mycompasstv_freesound-383167.mp3 | 173.676 s | mp3 44100 Hz | Creative Commons 0 | none req. (courtesy: mycompasstv) |
| voice_vietnamese-theatre-1928_commons_xu-an-bang-qui-phi.ogg | 192.653 s | vorbis 44100 Hz | Public domain | none legally (see Credits block) — ORIGINAL file, not a preview |
| whoosh_reverse-swell_qvantor_freesound-877966.mp3 | 3.343 s | mp3 48000 Hz | Creative Commons 0 | none req. (courtesy: Qvantor) |
| coins_pouring_thewoodlandnomad_freesound-363089.mp3 | 8.668 s | mp3 44100 Hz | Creative Commons 0 | none req. (courtesy: TheWoodlandNomad) |
| coins_handing-04_anthousai_freesound-336567.mp3 | 1.254 s | mp3 48000 Hz | Creative Commons 0 | none req. (courtesy: Anthousai) |
| chain_whip-crack_mycompasstv_freesound-456897.mp3 | 15.215 s | mp3 48000 Hz | Creative Commons 0 | none req. (courtesy: mycompasstv) — peaks 0.0 dB |
| plate_shatter_jcsg_freesound-565642.mp3 | 2.202 s | mp3 44100 Hz | Creative Commons 0 | none req. (courtesy: jc.sg) |
| night_crickets_sengjinn_freesound-175020.mp3 | 60.433 s | mp3 48000 Hz | Creative Commons 0 | none req. (courtesy: sengjinn) — max −29.4 dB, gain up |
| wind_forest-loop_noxsound_freesound-530908.mp3 | 41.038 s | mp3 48000 Hz | Creative Commons 0 | none req. (courtesy: Nox_Sound) — max −20.9 dB |
| crowd_mob-voices_fillmat_freesound-384401.mp3 | 139.308 s | mp3 44100 Hz | Creative Commons 0 | none req. (courtesy: FillMat) |
| crowd_battle-screams_florianreichelt_freesound-563011.mp3 | 18.493 s | mp3 48000 Hz | Creative Commons 0 | none req. (courtesy: florianreichelt) |
| fire_crackling-01_kingsrow_freesound-181563.mp3 | 34.211 s | mp3 44100 Hz | Creative Commons 0 | none req. (courtesy: kingsrow) |
| wing_large-bird-flutter_anebulafont_freesound-651753.mp3 | 4.470 s | mp3 48000 Hz | Creative Commons 0 | none req. (courtesy: anebulafont) — max −11.6 dB |
| boom_cinematic_qvantor_freesound-879258.mp3 | 6.079 s | mp3 48000 Hz | Creative Commons 0 | none req. (courtesy: Qvantor) |
| magic_glittery-glissando_opticaillusions_freesound-521885.mp3 | 8.173 s | mp3 44100 Hz | Creative Commons 0 | none req. (courtesy: opticaillusions) |

All 19 Freesound files are **PREVIEW** HQ MP3 derivatives (originals are WAV/AIFF behind Freesound login). The Commons OGG is the original file. Total 20 files / 17.8 MB — the overnight agent should re-download Freesound originals (WAV) from the source pages above before final mix if lossless masters are required; licences already verified here transfer to those same recordings.

## Gaps + substitutes

1. **Authentic Vietnamese hát ru by an older woman — NOT FOUND.** Searched Freesound, Openverse, Wikimedia Commons (incl. Category:Audio files in Vietnamese — only 4 files, none a lullaby; Category:Music of Vietnam audio = only the 1928 cải lương file), Internet Archive ("hat ru", "ru con", Vietnam lullaby/folk-song queries — results were pop playlists, spoken word, or NC/ND/unlicensed rips), Pixabay (403 in this lane; search results show generic mother-humming, no VN hát ru). Nearest substitutes kept: Pennywind humming (dry, wordless, room-recorded — closest "grandmother in a room" texture, but a younger woman), Iamgiorgio mother singing C5 (a mother to a baby, quiet), drotzruhn byssanlull hum (a complete musical lullaby phrase, Swedish tune). **Recommendation:** use Pennywind hum as the b02/b11 grandmother *texture*, and compose/perform the actual "À ơi" motif (beats.json motif A) over it or replace it — do not label any substitute as Vietnamese hát ru in credits or description. If a real hát ru is essential, it needs a permitted human recording (brief forbids self-recording by the user) or a licensed ethnographic release negotiated separately.
2. **Vietnamese chèo / quan họ / hò chant (clean, modern) — NOT FOUND** under an accepted licence. The one authentic Vietnamese free recording found is the 1928 cải lương side (PD, Commons): valuable as a timbre/phrase reference and for very short buried samples, not as a clean choir pad. Generic chant coverage: qubodup shout (English words — chop), adharca wordless phrase (lyric-safe, thin), Chinese Buddhist monk chant (Asian chant colour, sutra words). Label all three GENERIC in the session; none is evidence of Vietnamese chant.
3. **Incense foley — NOT FOUND** as a distinct free recording. Substitute: sengjinn night crickets (night bed) + kingsrow fire crackle run very low for altar/incense air in b04. A mixer can fake incense by low-passed crackle pops; do not claim a real incense recording.
4. **Older-woman voice timbre — NOT FOUND** ("elderly woman singing" returned zero Openverse results). All voice substitutes are younger/mother voices; age the grandmother by processing (low-pass, slow vibrato-free phrasing) only if the director auditions it as acceptable — or re-record under a proper release outside this lane.
5. **Phoenix wing** is a real large-bird flutter (not a designed phoenix whoosh) — layer it with the Qvantor whoosh family (877966 riser / 877974 candidate) at b09c for scale. The OpenGameArt CC0 "Large Wings Flap" was found but not kept (Freesound flutter preferred; see Sources).

## Credits block (paste into YouTube description)

```
Sound effects and voices (free licences, verified 2026-12-08):
"byssanlull.wav" by drotzruhn — CC BY 4.0 (Freesound 405202) [only if used]
"Xử án Bàng Quí Phi (c. 1928)" — cải lương, Phước Cương troupe — Public domain (Wikimedia Commons)
All other voice/SFX recordings are CC0 / Creative Commons 0 (no attribution required; courtesy credits):
woman humming — Pennywind (Freesound 816688); C5_mother singing — Iamgiorgio (371307);
To War shout — qubodup (161967); High chant — adharca (319254);
Buddhist Monk Chant, China — mycompasstv (383167);
Reverse Swell — Qvantor (877966); Coins Being Poured — TheWoodlandNomad (363089);
coins 04 — Anthousai (336567); whip crack with chain — mycompasstv (456897);
Plate Break 1 — jc.sg (565642); Night field crickets — sengjinn (175020);
Wind forest loop — Nox_Sound (530908); Crowd/Mob voices — FillMat (384401);
Battle screams — florianreichelt (563011); Fire Crackling 01 — kingsrow (181563);
Large bird wing flutter — anebulafont (651753); Cinematic Boom — Qvantor (879258);
Glittery Glissando — opticaillusions (521885).
Full licence ledger: LICENSES.tsv (sb-audio/voice), each line quoting the licence as stated on its source page.
```

## Sources

- Freesound sound pages (licence + specs read per page): Pennywind 816688, Iamgiorgio 371307, drotzruhn 405202, qubodup 161967/161340, adharca 319254, mycompasstv 383167/456897, Qvantor 877966/877974/879258, TheWoodlandNomad 363089, Anthousai 336567, jc.sg 565642, abstraktgeneriert 233606, sengjinn 175020, Nox_Sound 530908, FillMat 384401, florianreichelt 563011, kingsrow 181563, anebulafont 651753, EminYILDIRIM 563018, heroman 508082 (rejected NC) — URLs in candidate tables.
- Qvantor packs: Synthesized Whooshes/Transitions/Wind (46647), Cinematic Booms/Trailer Hits (46705) — pack pages state CC0.
- Wikimedia Commons: File:Xử án Bàng Quí Phi (c. 1928).ogg (PD; source Free Music Archive/Excavated Shellac); Category:Audio files in Vietnamese; Category:Music of Vietnam.
- Internet Archive advancedsearch (discovery/rejection evidence): hat ru / ru con / Vietnam lullaby & folk queries; Montagnards LP item (unverified, rejected).
- Openverse audio API (discovery): lullaby/humming/chant/coins/chain/plate/fire/wing/boom/shimmer/crowd queries; licences re-verified on Freesound pages.
- Pixabay (discovery only, 403 to fetch): C5 mother singing 80947; Vietnamese/lullaby search pages.
- OpenGameArt "Large Wings Flap" (CC0, candidate not kept): https://opengameart.org/content/large-wings-flap

## Done-check re-read (2026-12-08)

- Every required sound (V1–V2, S1–S11) has ≥1 kept file or a NOT FOUND/PARTIAL row with a substitute: V1 NOT FOUND authentic + 3 labelled substitutes; V2 PARTIAL + 4 kept (1 authentic PD theatre, 3 generic); S5 PARTIAL + substitute; all others VERIFIED with kept files. ✓
- Every kept file exists on disk in `_mb/sb-audio/voice/`, passes ffprobe (durations above match source pages), and has a licence + credit + source URL + fetch date in `LICENSES.tsv`. ✓
- No CC-BY-NC or CC-BY-ND anywhere in kept files (NC items explicitly rejected: heroman 508082, Robinhood76 66285). The only attribution-required kept file is drotzruhn 405202 (CC BY 4.0), credit line recorded. ✓
- Scratch scripts/outputs in this folder (`_search*.py/txt`, `_verify.*`, `_download.py`, `_finalize.py`, `_loud.py`, `_kept.json`, `_downloaded.json`, `_qvantor.py`, `_pix.py`) are working files, not deliverables.
