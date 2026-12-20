- Length: 60.208 s (1445 f @ 24 fps), 1920x1080 H.264 + AAC, 46.19 MB, -14.3 LUFS, true peak -1.5 dBTP, 27 cuts, 3 Vietnamese captions.
- Takes made: t05, t06, t07, t08, t09, plus one retake t07b (kept, replaces old t07); real windows locked for t01, t02b, t03 (camtest), t04 (pilot).
- Credits used: 110 lane credits total (10 of 10 lane calls including pilot t04); 60 credits / 6 paid calls this run (t05-t09 = 50, t07 retake = 10).
- Best seconds: 10.4-12.4 s t03 barrel climb/clash; 24.2-26.0 s t05 ridge grapple/hurl; 30.4-32.0 s t06 cliff leap/flip/slam; 38.6-40.6 s t07b palm strike + water ring; 47.2-48.5 s t08 mid-air leap; 54.6-56.6 s t09 storm break.
- Weakest seconds (final v3, 6 fps strip): 3.3-4.3 s t01 c03 amber silk still reads as an orange cloud at frame-left; 16.9-17.9 s and 20.0-21.0 s t04 water-hoop around Thủy Tinh, soft/abstract; 33.0-34.0 s t06 splash with kicking legs held ~0.8 s; 50.8-51.8 s t08 white-out flash longest bright beat.
- Fixes done in two passes (v1 -> v2 -> v3): fixed loudness (-15.5 -> -14.5 -> -14.3 LUFS; limiter 0.50 -> 0.80), tightened c03 crop 1.25x -> 1.35x and shortened it, trimmed t09 tail to cut the green daylight morph, extended t02b c06 (+20 f) and re-balanced t05 to 192 f; `check_final.py` PASS on v3.
- What a retake would fix: c03/t01 amber silk cloud (needs a prompt without billowing silk) and t04 water-hoop clarity if more calls existed; the t07b retake already replaced old c21's palm-only tail with palm + Thủy Tinh visible throughout.
- Sound: 130 SFX cues retimed to actual contact frames (pack credits below, take audio muted); score candA "Amber Dusk" picked by measured arc correlation +0.683 vs candB "Heroic Dawn" +0.619, 61.50 s after 1.58 s lead trim, decoded from the Flow Music stream (WAV export returned 403).

## Credits / licences
- Score: Flow Music track "Amber Dusk" generated free via the local chat driver from `prompts/score-cand-a.txt` (lane stfa); candidate B "Heroic Dawn" kept at `music/candB-Heroic-Dawn.m4a`.
- SFX pack: `productions/tuong-gioi-storyboard/v11/audio/sfx` (`LICENSES.tsv`):
- gong.wav / horn.wav: derived from cong-chieng_gong-pagoda by kevp888 (Kevin Luce), Freesound 578506, CC BY 4.0
- stomp.wav: derived from trong-cai_asian-drums by kevp888 (Kevin Luce), Freesound 578508, CC BY 4.0
- CC0 courtesy credits: boom/thunder/suckback/riser (Qvantor, Freesound 879258 / 877966), hit (robertmcdonald, 139507), clap (worthahep88, 319217), whoosh (anebulafont, 651753), chain (mycompasstv, 456897), coins (TheWoodlandNomad, 363089), plate (jc.sg, 565642); drone own synthesis
