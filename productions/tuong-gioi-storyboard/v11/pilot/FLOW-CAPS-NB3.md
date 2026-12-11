# Flow image-prompt caps — NB3 probe (2026-12-11, lane v11sheets)

Method: no generation. New Flow project on Personal Pro `/u/1` (balance 940 before probe), uploaded 12 distinct PNGs (`probe01.png`–`probe12.png`, Temp copies) in one batch via the ingredient picker, then attached them one by one with the lane driver (`probe_attach` in `v11/pilot/lanes/v11sheets/nb3_drive.js`). No prompt was filled and nothing was submitted. Evidence: `v11/pilot/lanes/v11sheets/probe_result.json`, `balance_log.jsonl`.

## Result: 12 images accepted simultaneously, in attach order

| attach # | file | ingredient count after |
|---:|---|---:|
| 1 | probe01.png | 1 |
| 2 | probe02.png | 2 |
| 3 | probe03.png | 3 |
| 4 | probe04.png | 4 |
| 5 | probe05.png | 5 |
| 6 | probe06.png | 6 |
| 7 | probe07.png | 7 |
| 8 | probe08.png | 8 |
| 9 | probe09.png | 9 |
| 10 | probe10.png | 10 |
| 11 | probe11.png | 11 |
| 12 | probe12.png | 12 |

- All 12 attaches succeeded on the first click attempt each; no "maximum/limit/too many" message appeared at any count up to 12 (`maxSnippet: null` for every attach).
- Order: chips appear in the prompt box in the order they are attached (left-to-right as clicked). In the accessibility snapshot every chip is labelled only "Ingredient" (no filename), so the prompt text must bind roles by position — "image 1 is …, image 2 is …" in attach order (the N1 pattern used by this lane).
- Extension attempt: reopening the same project in a new tab (`probe_more_result.json`, probe13–probe16) found the prompt-box ingredients cleared on reopen (count restarted at 0; the 4 new files attached onto the empty prompt). So 13–16 simultaneous was **not** cumulatively tested; the verified simultaneous acceptance is **12**. The NB3 platform docs cited in the v11 plan claim up to 14 reference images — consistent with ≥12, unverified beyond 12 here.
- Practical rule for this project: attach references in the generation session itself, in the exact order the prompt names them; do not rely on prompt ingredients persisting across a project reopen.
- Credits: probe submitted no generation; balance read 940 before probe and no NB3 call was made.
