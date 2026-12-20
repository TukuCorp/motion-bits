# Sound-effect plan — lane c-manhua (stfc)

Source of every effect: the licensed pack `productions/tuong-gioi-storyboard/v11/audio/sfx/` (copied list below, credits as in its `LICENSES.tsv`). No other samples. Events live in `film/sfx.json` keyed by cut id and cut-relative second, so `assemble.py` places them from `edl.json` after a retake.

## How the track is built
1. **Score**: chosen candidate from `film/music/` (two candidates A/B in `music-A.wav`, `music-B.wav`; picked by measured loudness shape against the film's arc: tense 0–7.6 s, rising fight 7.6–34.6 s, peak 34.6–48.9 s, final surge 48.9–56.2 s, release 56.2–63.4 s). Score is the bed at about -14 LUFS integrated; final master within -14 ± 1 LUFS, true peak ≤ -1 dBTP.
2. **Pack SFX**: mixed on a parallel bus (-3 dB under the score's peaks), cut-relative from `sfx.json`. The four big hits sit on the exact contact frames of the code-built impact frames: IF1 c14 + 0.750 s, IF2 c17 + 0.000 s, IF3 c20 + 0.250 s, IF4 c23 + 0.333 s. Panel slam/shatter moments get the whoosh/plate pair.
3. **Take audio**: each take's own stereo track kept only as low-level ambience where it fits; any span whose audio is judged (by inspection) to carry speech or music is dropped for that take (set in `takes.md`, applied by `take_audio.drop_if_speech_or_music`). No attempt is made to filter out speech: the whole take's audio is dropped if in doubt.
4. **Master**: score + SFX + take ambience summed, loudness-normalised to -14 ± 1 LUFS, limiter at -1 dBTP, 0.4 s fade-out at the last frame.

## Pack credits (from `productions/tuong-gioi-storyboard/v11/audio/sfx/LICENSES.tsv`)
| file | source | licence | credit |
|---|---|---|---|
| `gong.wav` | Freesound 578506 (gong-pagoda) | CC BY 4.0 | kevp888 (Kevin Luce), www.freesound.org |
| `hit.wav` | Freesound 139507 (drum-hit) | CC0 1.0 | none required; robertmcdonald |
| `stomp.wav` | Freesound 578508 (asian-drums) | CC BY 4.0 | kevp888 (Kevin Luce), www.freesound.org |
| `clap.wav` | Freesound 319217 (stickclacks) | CC0 1.0 | none required; worthahep88 |
| `boom.wav` | Freesound 879258 (cinematic boom) | CC0 1.0 | none required; courteously Qvantor |
| `thunder.wav` | derived from Freesound 879258 (pitched -4 st) | CC0 1.0 | none required; courteously Qvantor |
| `suckback.wav` | Freesound 877966 (reverse swell) | CC0 1.0 | none required; courteously Qvantor |
| `riser.wav` | derived from Freesound 877966 (slowed) | CC0 1.0 | none required; courteously Qvantor |
| `whoosh.wav` | Freesound 651753 (large bird wing flutter) | CC0 1.0 | none required; courteously anebulafont |
| `horn.wav` | derived from Freesound 578506 (pitched -3 st, slow attack) | CC BY 4.0 | kevp888 (Kevin Luce), www.freesound.org |
| `chain.wav` | Freesound 456897 (whip crack with chain) | CC0 1.0 | none required; courteously mycompasstv |
| `coins.wav` | Freesound 363089 (coins pouring) | CC0 1.0 | none required; courteously TheWoodlandNomad |
| `plate.wav` | Freesound 565642 (plate break) | CC0 1.0 | none required; courteously jc.sg |
| `drone.wav` | v11music local synthesis, own work | own work | v11music lane |

CC BY 4.0 files used here (`gong.wav`, `hit.wav`-line not needed, `stomp.wav`, `horn.wav`) carry their credits in the table above; `coins.wav` and `clap.wav` are listed for completeness but unused.

## Cut-by-cut intent (skeleton; full timings in `sfx.json`)
| cut | exchange | sound |
|---|---|---|
| c01 | setup | soft distant gong + low drone under caption 1; rain/cloth from T1 ambience |
| c02 | setup | silk whoosh of the sash; T1 ambience |
| c03 | setup | water swell (suckback) under Thủy Tinh, short riser, staff thump |
| c04 | x1 | whip whoosh + chain lash + boom on the staff strike |
| c05 | x1 | riser, foot stomp, whoosh for the vault |
| c06 | x1 | boom + hit + plate at the staff/heel contact, whoosh as Thủy Tinh is thrown |
| c07 | x2 | pivot stomp, spear-throw whoosh, riser with the flying rock |
| c08 | x2 | hit + boom + plate at the split |
| c09 | x2 | wing whooshes for the Lạc-bird flock |
| c10 | x3 | long suckback (flood drawn off the paddies), riser, horn swell of the water head |
| c11 | x3 | horn + whoosh + water stomp as the wave drives forward |
| c12 | x3 | thunder + whoosh + boom on the stilt houses |
| c13 | x3 | staff stomp + boom + riser for the echelon shelves, drum taps for the ledge |
| c14 | x3 | **IF1**: boom + hit + plate + low thunder at 0.750 s |
| c15 | x3 | soft gong under caption 2, two far drum beats |
| c16 | x4 | panel whoosh, long riser to contact, push-off stomp |
| c17 | x4 | **IF2**: boom + hit + plate (panel shatter) + thunder at 0.000 s |
| c18 | x4 | apart-whoosh, down-draft, flood boom as Thủy Tinh plunges |
| c19 | x5 | whoosh + spear hiss (chain) + hit + stomp at the shoulder strike |
| c20 | x5 | **IF3**: plate + hit + boom + spray whoosh at 0.250 s |
| c21 | x5 | gong + drum stroke, thunder, riser as the ridge lifts |
| c22 | x6 | big suckback, horn, riser, surge boom |
| c23 | x6 | **IF4**: boom + hit + plate (panel shatter) + thunder + gong at 0.333 s |
| c24 | x6 | retreat whoosh, drain, far boom, soft gong for the emerging roofs |
| c25 | close | drone + soft water rise (uneasy, quiet) |
| c26 | close | far boom + distant thunder + foam whoosh |
| c27 | close | last soft gong under caption 3, drone dying out |
