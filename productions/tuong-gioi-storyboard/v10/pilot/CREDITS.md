# v10 pilot Credits ledger (v10pveo)

Hard cap: 30 credits total. Order: /u/0 work first while balance >= quote, then /u/1 personal Pro.
Models: b06 Veo 3.1 Lite F2V native 720p 10cr/8s; b11 Veo 3.1 Fast F2V (live quote, expected ~20cr). Frames-only (no @Linh).

| time_utc | account | shot_take | event | balance | running_spent | note |
|---|---|---|---|---|---|---|
| 2026-12-11T04:32:32Z | work | -_t- | before_b06_t1 | 50 | 0 | work /u/0 open read |
| 2026-12-11T04:37:42Z | work | b06_t1 | approve_spend10 | - | 10 | plain Approve clicked after probe quote verified (quote=10); running_spent incremented |
| 2026-12-11T04:40:11Z | work | b06_t1 | after_b06_t1 | 40 | 10 | 50-40=10cr b06_t1 work |
| 2026-12-11T04:40:31Z | personal | -_t- | before_b11_t1 | 940 | 10 | personal /u/1 open read; work u/0=40 has no Fast in Video defaults, Fast epic must use Pro |
| 2026-12-11T04:49:54Z | personal | b11_t1 | after_b11_t1_not_shot | 940 | 10 | Fast not offered; agent probe only, no approve; expect 940 unchanged |
| 2026-12-11T05:01:07Z | work | -_t- | before_b11_t1 | 40 | 10 | work /u/0 open read (v10pveo2, Lite 10cr planned) |
| 2026-12-11T05:02:11Z | work | b11_t1 | approve_spend10 | - | 20 | plain Approve clicked after probe quote verified (quote=10); running_spent incremented |
| 2026-12-11T05:03:57Z | work | b11_t1 | after_b11_t1 | None | 20 | 40-30=10cr b11_t1 work Lite (v10pveo2) |
| 2026-12-11T05:04:24Z | work | b11_t1 | after_b11_t1_home | 30 | 20 | home re-read after edit-page read failed (None); 40-30=10cr b11_t1 work Lite |

## Reconciliation

- Work `/u/0`: open read **50 credits** → **40** after `b06_t1` (**10** spent). Work spend: **10**.
- Personal Pro `/u/1`: open read **940 credits** → **940** after the b11 Fast probe (**0** spent; no Approve ever clicked for b11 — the agent replied Fast is not in the model list, so no confirmation radios ever appeared). Personal spend: **0**.
- **total_spent = 10 credits (<= 30 hard cap)** = 1 paid take × 10 cr (`b06_t1` Lite). b11 was not shot (Fast not offered on either account — see `FLOW-CAPS.md`), so no Fast/Omni/Quality spend occurred and no retake was needed for b06 (strip accepted, no hard defect). No filter deletions, no refunds.
- The single paid take's live probe was read before Approve: "generate 1 eight-second video interpolating between your start and end frames … costing 10 credits?" with Veo 3.1 - Lite; `running_spent + 10 <= 30` verified before the plain **Approve**; **"Always approve in project" never clicked**. No 360p Omni anywhere; no sign-in / account-switch / 2FA / captcha prompt ever appeared.
- Remaining pilot budget: **20 cr unspent**, held for t1m0's decision on b11 (Lite reassign = 10 cr fits; Omni 720p = 24 cr would exceed the cap at 10 + 24 = 34).

## Reconciliation

- Work `/u/0`: open read **50 credits**, then **40** after `b06_t1` (**10** spent). Work spend: **10**.
- Personal Pro `/u/1`: **940** before b11 (PRO, resets 23 Dec) → **940** after the b11 probe. Personal spend: **0** (no Approve ever clicked for b11; the agent replied Fast is unavailable instead of offering radios).
- **total_spent = 10 credits (<= 30 hard cap)** = 1 paid take (b06 Lite, 10 cr). b11 Fast was not shot: Fast appears in neither account's Video-defaults selector and the agent on Personal Pro stated it is not in the current model list (see `FLOW-CAPS.md`); per the brief, "if Fast is not offered, do NOT shoot b11."
- The one paid take's live probe was read before Approve: "generate 1 eight-second video … Veo 3.1 - Lite … costing 10 credits?" — `running_spent + 10 <= 30` verified; **plain Approve only, "Always approve in project" never clicked**. No 360p Omni, no Quality, no sign-in / account-switch / 2FA / captcha prompt ever appeared. Google's in-page account switcher never used (accounts switched by closing the tab and opening the other `/u/` URL directly).

## Reconciliation (v10pveo2, 2026-12-11) — b11 Lite take

- Brief: `v10/briefs/v10pveo2.md` (Veo 3.1 **Lite** reassignment for b11; Fast is not offered on either account — see `FLOW-CAPS.md`). This run spent **10 cr**, 1 take only, no retake.
- Work `/u/0` (routed first, per brief): open read **40 credits** (`before_b11_t1`, 2026-12-11T05:01:07Z) → **30** on the home re-read after the take (`after_b11_t1_home`, 2026-12-11T05:04:24Z). Work spend this run: **10** (40 − 30). The intervening `after_b11_t1` row (balance `None`) was a failed balance read on the `/edit/` page, where the header-avatar selector does not exist; it spent nothing and is superseded by the home re-read (30) in the same tab after navigating back to `https://flow.google.com/u/0/`.
- Personal Pro `/u/1`: **not used** this run (`/u/0` had 40 cr ≥ 10 and was not peak-blocked at ~05:00 UTC). No `/u/1` balance read, no spend; its last ledger state remains 940 → 940 (0 spent, from v10pveo).
- **total_spent = 20 credits (<= 30 pilot hard cap)** = `b06_t1` Lite 10 cr (v10pveo) + `b11_t1` Lite 10 cr (v10pveo2). Running spent: 10 → 20. Remaining pilot budget: **10 cr unspent**. No filter deletions, no refunds, no Omni/Quality/Fast spend.
- The paid take's live probe was read before Approve: "I'll generate 1 eight-second video using Veo 3.1 - Lite by interpolating between your start and end frames … costing 10 credits?" (evidence: `v10/pilot/lanes/v10pveo2/probe_b11_t1.json`); `running_spent (10) + quote (10) = 20 <= 30` verified by the lane guard; **plain Approve only** clicked (`clickedRadio=Approve`), **"Always approve in project" never clicked**. Model selector on Work offered Omni 1.2 Flash + Veo 3.1 - Lite and Lite was verified selected (`modelSelected=Veo 3.1 - Lite`); `ingredients=2` (start then end frame, no `@Linh` token). No sign-in / 2FA / captcha / account-switcher prompt ever appeared; the in-page account switcher was never used.
- Take file: `v10/pilot/takes/b11.mp4` (720p Original size download; ffprobe in `v10/pilot/lanes/v10pveo2/NOTES.md`).

