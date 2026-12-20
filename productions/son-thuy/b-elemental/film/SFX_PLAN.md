# Sound-effect plan — lane stfb (film B)

Sources: licensed pack `productions/tuong-gioi-storyboard/v11/audio/sfx/` (14 files, credits below) + the instrumental score chosen in stage 3.
No take audio by default: pilot `B.mp4` audio measures mean −20.2 dB / max −1.9 dB and has not been verified free of speech/music; only add a take's own audio if a stage 3 check finds it speech-free (brief: remove any speech or music in the takes' audio).

## Rules for the mix
1. Every hit cue is placed on the **contact frame** of its cut (frame = round(t × 24)); `film/mix_audio.py` (stage 3) reads the cue sheet below and takes all times from `film/edl.json` anchors so a re-time never desyncs a hit.
2. Level plan: score bed carries the music; hits 3–6 dB above the bed, tails (gong, thunder, drone) lower; final `loudnorm` 2-pass to **−14 LUFS, TP ≤ −1.0 dBTP**, 48 kHz stereo.
3. Layers per big beat: `suckback`/`riser` (wind-up) → `whoosh` (body in flight) → `clap`/`stomp` (grip/stamp contact) → `hit`/`boom` (body or matter impact) → `plate` (ice break) / `coins` (pearls & coral) → `gong`/`thunder` (ring-out).
4. Sound effects are all from the pack (no new paid assets); files used are trimmed to the transient, faded 30–80 ms, and summed with `amix normalize=0`.
5. Keep `gong.wav`, `stomp.wav`, `horn.wav` credits in `film/NOTES.md` (CC BY 4.0, kevp888 / Kevin Luce, freesound.org).

## Pack quick reference (measured durations)
| file | dur | what it is | licence / credit |
|---|---|---|---|
| gong.wav | 3.50 s | bronze gong (pitch −0.5, onset ~0 s) | CC BY 4.0 — kevp888 or Kevin Luce, www.freesound.org (freesound 578506) |
| stomp.wav | 0.60 s | single trống cái thump | CC BY 4.0 — kevp888 or Kevin Luce, www.freesound.org (freesound 578508) |
| horn.wav | 3.00 s | gong swell, slow 0.8 s attack | CC BY 4.0 — kevp888 or Kevin Luce, www.freesound.org (freesound 578506) |
| hit.wav | 1.54 s | trống đồng / substitute drum hit | CC0 — robertmcdonald (freesound 139507) |
| boom.wav | 1.60 s | cinematic low boom (HP40) | CC0 — Cinematic Boom by Qvantor (freesound 879258) |
| thunder.wav | 3.50 s | boom pitched −4 st, 3.5 s | CC0 — derived from Qvantor 879258 |
| suckback.wav | 2.15 s | reverse swell into a hit | CC0 — Reverse Swell 2.5s by Qvantor (freesound 877966) |
| riser.wav | 6.31 s | long reverse-swell build | CC0 — derived from Qvantor 877966 |
| whoosh.wav | 2.20 s | wing-flutter whoosh (body/air movement) | CC0 — anebulafont (freesound 651753) |
| chain.wav | 1.50 s | whip crack / lash | CC0 — mycompasstv (freesound 456897) |
| plate.wav | 1.20 s | ceramic break = ice shatter substitute | CC0 — Plate Break 1 by jc.sg (freesound 565642) |
| clack.wav → clap.wav | 0.40 s | stick clacks = phách / palm-grip snaps | CC0 — worthahep88 (freesound 319217) |
| coins.wav | 2.40 s | pearls & coral pouring across the deck | CC0 — TheWoodlandNomad (freesound 363089) |
| drone.wav | 5.50 s | low A1 drone loop (own synthesis, v11music lane) | own work |

## Cue sheet (film time in s and frames at 24 fps; EDL 63.417 s, 1522 frames)

| # | film s | frame | cut / anchor | event | files (layers) | gain guide |
|---|---|---|---|---|---|---|
| 1 | 0.15 | 4 | S1 title | gong + low drone swell under title | horn.wav (0.0) + drone.wav loop (fade out by 2.6) | −8 dB / −20 dB |
| 2 | 4.20 | 101 | O1 | Mỵ Nương's palm meets the tray (soft) | clap.wav (single clack) | −18 dB |
| 3 | 7.30 | 175 | O2 | Thủy Tinh sweeps both arms; river swells into a standing wall | suckback.wav (5.2→7.3) + horn.wav (7.3) | −14 / −12 dB |
| 4 | 9.62 | 231 | F1 +0.08 | water whip lashes across the shore | chain.wav | −8 dB |
| 5 | 10.55 | 253 | F1 +1.0 | Sơn Tinh clamps the coil and hauls (grip + strain) | clap.wav + stomp.wav (10.55) | −10 / −12 dB |
| 6 | 11.55 | 277 | F2 +0.0 | Thủy Tinh leaves the ground, flies right→left | whoosh.wav | −10 dB |
| 7 | 12.28 | 295 | F2 +0.70 | Thủy Tinh slams headfirst into the shallows | boom.wav + hit.wav + whoosh tail | −5 / −8 dB |
| 8 | 13.22 | 317 | F3 +0.26 | rock pillar jumps up from the mud | stomp.wav + boom.wav (light, HP) | −10 / −14 dB |
| 9 | 14.10 | 338 | F3 +1.14 | two-palm wave curls around the rock and drives Sơn Tinh back | whoosh.wav + hit.wav (14.6) | −8 / −9 dB |
| 10 | 15.80 | 379 | F4 +0.26 | ice races across the shallows; water tail cracks up | plate.wav (thin, 0.6 vol) + chain.wav (16.35) | −12 / −12 dB |
| 11 | 16.78 | 403 | F4 +1.24 | Sơn Tinh stamps; flat slab cracks free | stomp.wav + plate.wav (17.0) | −8 / −12 dB |
| 12 | 17.80 | 427 | F5 +0.13 | slab skims across the ice, spray hissing | whoosh.wav (trimmed 0.9 s) | −12 dB |
| 13 | 19.12 | 459 | F5 +1.45 | grip: sleeve and belt cloth clamped | clap.wav (double) | −10 dB |
| 14 | 19.95 | 479 | F6 +0.12 | suck-in before the hip throw | suckback.wav (ends 20.75) | −12 dB |
| 15 | 20.75 | 498 | F6 +0.92 | Thủy Tinh slammed onto the ice sheet | boom.wav + hit.wav | −4 / −8 dB |
| 16 | 20.80 | 499 | F6 +0.97 | ice sheet splits into broken floes | plate.wav + chain.wav (light) | −9 / −14 dB |
| 17 | 22.20 | 533 | F7 +0.08 | Sơn Tinh pushes off the stone terrace | stomp.wav + whoosh.wav | −10 / −10 dB |
| 18 | 23.70 | 569 | F7 +1.58 | apex of the leap: double hammer-fist cocked | suckback.wav (ends 24.50) | −11 dB |
| 19 | 24.45 | 587 | F8 +0.24 | funnel catches him, spinning | whoosh.wav + chain.wav (twirl) | −11 / −13 dB |
| 20 | 25.70 | 617 | F8 +1.49 | funnel whips down, drives him into the river | boom.wav + hit.wav | −4 / −7 dB |
| 21 | 26.70 | 641 | F9 +0.28 | Thủy Tinh's palm drives down | whoosh.wav (short) | −12 dB |
| 22 | 27.20 | 653 | F9 +0.78 | column leaps up and freezes, clamping the fist | plate.wav + chain.wav (ice crack, 27.4) | −9 / −12 dB |
| 23 | 29.00 | 696 | F10 +0.29 | Thủy Tinh's fingers rest on the ice cuff; drone tension | drone.wav loop (28.8→31.0) | −18 dB |
| 24 | 30.45 | 731 | F10 +1.74 | ice creaks, frost creeps (pre-hit hush) | suckback.wav (ends 31.10) + chain.wav (soft) | −14 / −16 dB |
| 25 | 31.10 | 746 | F11 +0.27 | **headbutt contact** — gauntlet splits, arm tears free | hit.wav + stomp.wav + plate.wav (31.12) + boom.wav (light) | −4 / −8 / −6 / −10 dB |
| 26 | 32.70 | 785 | F12 +0.16 | Thủy Tinh recoils a step | stomp.wav (soft) | −14 dB |
| 27 | 33.45 | 803 | F12 +0.91 | Thủy Tinh sweeps an arm toward the river | whoosh.wav + suckback.wav (ends 35.45) | −11 / −13 dB |
| 28 | 35.30 | 847 | F13 +0.18 | Thủy Tinh's flood wave roars toward the village | whoosh.wav + riser.wav (35.1→41.7, low) | −9 / −16 dB |
| 29 | 35.50 | 852 | F13 +0.38 | **Sơn Tinh slams both palms into the bank** | stomp.wav ×2 (35.50, 35.58) + clap.wav | −5 / −10 dB |
| 30 | 35.62 | 855 | F13 +0.50 | curved stone levee + diagonal channel heave up | boom.wav + hit.wav | −6 / −8 dB |
| 31 | 37.42 | 898 | F14 +0.17 | flood strikes the levee | boom.wav + whoosh.wav | −5 / −8 dB |
| 32 | 37.75 | 906 | F14 +0.50 | water pours along the diagonal stone channel behind him | whoosh.wav (long) + chain.wav (37.9) | −9 / −13 dB |
| 33 | 39.55 | 949 | F15 +0.22 | current surges up under the barge | boom.wav (low) + suckback.wav (ends 39.85) | −7 / −13 dB |
| 34 | 39.95 | 959 | F15 +0.62 | bow lifts, deck tips, pearls and coral slide | chain.wav (creak) + coins.wav (40.0) | −12 / −10 dB |
| 35 | 40.65 | 976 | F15 +1.32 | Thủy Tinh topples into the rushing current | whoosh.wav + hit.wav (body in water) | −9 / −8 dB |
| 36 | 41.78 | 1003 | F16 +0.03 | rain column rises; ice whips arc across | riser.wav (41.72→48.0, low) + chain.wav (42.35) | −14 / −11 dB |
| 37 | 42.65 | 1024 | F16 +0.90 | Sơn Tinh stamps; higher terrace thrusts up | stomp.wav + boom.wav (light) | −7 / −11 dB |
| 38 | 44.05 / 44.55 / 45.05 | 1057 / 1069 / 1081 | F17 | climbing stamps, a higher terrace each time | stomp.wav ×3 + clap.wav on each | −8 / −14 dB |
| 39 | 44.78 | 1075 | F17 +0.95 | stone forearm swats an ice whip aside | clap.wav + plate.wav (thin) + hit.wav | −8 / −10 / −10 dB |
| 40 | 46.10 | 1106 | F18 +0.18 | rain column and stepped pillar rise to the cloud line | riser.wav (46.1→52.2, building) + whoosh.wav | −10 / −13 dB |
| 41 | 47.95 | 1151 | F18 +2.03 | summit ledge locks into place under the storm | gong.wav + thunder.wav (48.0) + stomp.wav | −10 / −9 / −9 dB |
| 42 | 48.60 | 1166 | F19 +0.27 | **headbutt shatters the ice shell** | hit.wav + boom.wav + plate.wav (48.62) + stomp.wav | −3 / −7 / −5 / −8 dB |
| 43 | 50.50 | 1212 | F20 +0.17 | Sơn Tinh drops hips, grips sleeve and belt cloth | clap.wav (double) + suckback.wav (ends 50.70) | −10 / −12 dB |
| 44 | 50.70 | 1217 | F20 +0.37 | **stamp; stone spur thrusts up under Thủy Tinh's foot** | stomp.wav + hit.wav + boom.wav (light) | −4 / −7 / −10 dB |
| 45 | 52.25 | 1254 | F21 +0.17 | pivot: the vật over-shoulder throw launches | whoosh.wav + riser.wav tail | −8 / −10 dB |
| 46 | 53.00 | 1272 | F21 +0.92 | Thủy Tinh horizontal in the air, hurled off the peak | whoosh.wav (overlap) | −8 dB |
| 47 | 53.55 | 1285 | F21 +1.47 | **biggest hit**: throw peak accent | boom.wav + hit.wav + gong.wav + thunder.wav (53.6) | −2 / −5 / −6 / −7 dB |
| 48 | 54.80 | 1315 | C1 +0.09 | release: waters stream off the banks (soft air) | whoosh.wav (very soft) + drone.wav (fade) | −18 / −22 dB |
| 49 | 55.20 | 1325 | C1 +0.49 | Thủy Tinh lifts one hand; barge swings round downstream | horn.wav (soft, 55.2) | −14 dB |
| 50 | 58.00 | 1392 | C2 +0.29 | Mỵ Nương steps up beside the bronze drum | hit.wav (soft brush-like, low) | −18 dB |
| 51 | 61.00 | 1464 | S2 end card | uneasy return: soft gong + drone | gong.wav (slow decay) + drone.wav loop (61.0→63.4) | −12 / −20 dB |

Sparse by design: 51 cues, grouped in 8 clusters (one per exchange) with clean air around the title, the standoff (F10), and the release (C1–C2) so the score's hush and solo sáo read.

## Stage 3 checks for sound
- `ffmpeg -af loudnorm=print_format=json` 2-pass → integrated −14 ± 1 LUFS, true peak ≤ −1 dBTP.
- no clipping: `astats` max sample ≤ 0 dBFS, flat factor minimal; true peak check via `ebur128`.
- every contact-frame cue: verify placement by cross-correlating cue onset with the cut list in `edl.json` (script prints cue time vs cut start + offset).
- listen cannot be done by the agent: report measured numbers and leave the mix for the caller's review.
