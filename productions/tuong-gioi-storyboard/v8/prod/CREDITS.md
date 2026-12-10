# v8 Credits ledger (v8veo)

Hard cap: 100 credits total, <=2 takes/shot. Order: /u/0 work first if >=10, then /u/1 personal Pro.
Model: Veo 3.1 Lite F2V native 720p, 10 credits flat 8s. Frames-only (no @Linh).

| time_utc | account | shot_take | event | balance | running_spent | note |
|---|---|---|---|---|---|---|
| 2026-12-10T05:10:32Z | work | -_t- | before_s01_t1_work | 50 | 0 | work /u/0 open read |
| 2026-12-10T05:13:10Z | work | s01_t1 | after_s01_t1 | 40 | 10 | 50-40=10cr t1 |
| 2026-12-10T05:13:34Z | work | -_t- | before_s04_t1_work | 40 | 10 | fresh work tab |
| 2026-12-10T05:16:06Z | work | s04_t1 | after_s04_t1 | 30 | 20 | 40-30=10cr t1 |
| 2026-12-10T05:16:27Z | work | -_t- | before_s06_t1_work | 30 | 20 | fresh work tab |
| 2026-12-10T05:19:06Z | work | s06_t1 | after_s06_t1 | 20 | 30 | 30-20=10cr t1 |
| 2026-12-10T05:19:28Z | work | -_t- | before_s07_t1_work | 20 | 30 | fresh work tab |
| 2026-12-10T05:22:43Z | work | s07_t1 | flow_deleted_s07_t1 | 20 | 30 | FLOW_DELETED filter refund pending; net 0 planned |
| 2026-12-10T05:23:05Z | work | -_t- | before_s07_t2_work | 20 | 30 | after flow_deleted refund balance 20 |
| 2026-12-10T05:25:44Z | work | s07_t2 | after_s07_t2 | 10 | 40 | 20-10=10cr; t1 deleted refunded 0 net |
| 2026-12-10T05:26:23Z | work | -_t- | before_s08_t1_work | 10 | 40 | fresh work tab; u/0=10 last take here |
| 2026-12-10T05:29:05Z | work | s08_t1 | after_s08_t1 | 0 | 50 | 10-0=10cr t1; u/0 exhausted |
| 2026-12-10T05:29:42Z | personal | -_t- | before_s09a_t1_personal | 950 | 50 | u/0 exhausted 0; switch personal u/1 |
| 2026-12-10T05:32:22Z | personal | s09a_t1 | after_s09a_t1 | 940 | 60 | 950-940=10cr t1 personal |
| 2026-12-10T05:32:44Z | personal | -_t- | before_s09b_t1_personal | 940 | 60 | fresh personal tab |
| 2026-12-10T05:35:07Z | personal | s09b_t1 | after_s09b_t1 | 930 | 70 | 940-930=10cr t1 personal; Pass1 done spent70 |
| 2026-12-10T05:35:41Z | personal | -_t- | before_s07_retake_personal | 930 | 70 | Pass2; running70+10<=100 |
| 2026-12-10T05:38:30Z | personal | s07_t2 | after_s07_retake | 920 | 80 | 930-920=10cr retake paid#2; running80 |
| 2026-12-10T05:39:15Z | personal | -_t- | before_s08_retake_personal | 920 | 80 | Pass2; running80+10<=100 |
| 2026-12-10T05:42:31Z | personal | s08_t2 | flow_deleted_s08_retake | 920 | 80 | FLOW_DELETED; check refund balance |
| 2026-12-10T05:42:52Z | personal | -_t- | before_s08_retake2_personal | 920 | 80 | fresh personal tab; running80 |
| 2026-12-10T05:51:54Z | personal | s08_t2 | after_s08_retake | 910 | 90 | 920-910=10cr retake2; running90 |

## Reconciliation

- Work `/u/0`: 50 (open read) -> 40 (s01_t1, 10) -> 30 (s04_t1, 10) -> 20 (s06_t1, 10) -> 20 unchanged after s07 original t1 FLOW_DELETED (filter; balance verified 20, **0 net credits**, refunded) -> 10 (s07 safety-retry with neutral prompt, filed as s07_t2, 10) -> 0 (s08_t1, 10; account exhausted, tab closed, switched to /u/1, in-page account switcher never used). Work spend: **50**.
- Personal `/u/1`: 950 (switch read) -> 940 (s09a_t1, 10) -> 930 (s09b_t1, 10) -> 920 (s07 Pass-2 visual retake, filed as s07_t2 after superseding the safety-retry file to the lane folder, 10) -> 920 unchanged after s08 retake attempt 1 FLOW_DELETED (**0 net credits**, refunded) -> 910 (s08 retake attempt 2 with simplified prompt, filed as s08_t2, 10). Personal spend: **40**.
- Every paid take's live probe was read before Approve: "generate 1 8-second video using Veo 3.1 - Lite ... costing 10 credits?" Plain **Approve** only; **"Always approve in project" never clicked**. Running total checked `running_spent + 10 <= 100` before every Approve.
- **total_spent = 90 credits (<= 100 hard cap)** = 9 paid takes x 10 cr (s01_t1, s04_t1, s06_t1, s07 safety-retry, s08_t1, s09a_t1, s09b_t1, s07 retake, s08 retake). Two additional generations were filter-deleted at 0 net credits (s07 original prompt; s08 retake attempt 1) and are not counted as paid takes. Paid takes per shot <= 2 (s07: 2 paid; s08: 2 paid; all others: 1). No 360p Omni, no sign-in/account-switch/2FA/captcha ever occurred. s08 retake download first timed out at 420 s; project page was inspected (generation started, not deleted) and the download step re-run on the same project with no extra spend (v7 precedent).
