# v7 Credits ledger (v7flow pilot)

Hard cap: 60 credits total, <=2 takes/beat. Order: /u/0 work free first, /u/1 personal Pro only if /u/0 <10 or peak-blocked.
Model: Veo 3.1 Lite native 720p, 10 credits flat (8s v7_03/v7_05, 6s v7_06). Frames-only (@Linh combine unsupported per v7bible NOTES).

| time_utc | account | beat_take | event | balance | note |
|---|---|---|---|---|---|
| 2026-12-10T01:50:56Z | work | -_t- | before_v7_03_t1 | 8 | work /u/0 open |
| 2026-12-10T01:51:17Z | personal | -_t- | before_v7_03_t1_personal | 930 | work u/0=8 below 10; routing to personal per brief |
| 2026-12-10T01:59:44Z | personal | v7_03_t1 | check_after_approve_timeout_v7_03_t1 | 920 | after approve download wait1 timeout; checking deduction |
| 2026-12-10T02:00:40Z | personal | v7_03_t1 | after_v7_03_t1 | None | v7_03_t1 downloaded 720p Original |
| 2026-12-10T02:01:12Z | personal | v7_03_t1 | after_v7_03_t1_home | None | home read after edit-page miss; 930-920=10 for t1 |
| 2026-12-10T02:01:28Z | personal | v7_03_t1 | after_v7_03_t1_proj | 920 | project-page Account details read |
| 2026-12-10T02:01:45Z | personal | -_t- | before_v7_05_t1 | 920 | fresh personal tab |
| 2026-12-10T02:04:04Z | personal | -_t- | after_v7_05_t1 | 910 | fresh tab home read; 920-=>10cr t1 |
| 2026-12-10T02:04:23Z | personal | -_t- | before_v7_06_t1 | 910 | same fresh tab as after_v7_05 |
| 2026-12-10T02:09:19Z | personal | v7_06_t1 | check_after_v706_6s_refused | 910 | agent: Veo Lite frames only 8s; no radios, expect 910 unchanged |
| 2026-12-10T02:09:40Z | personal | -_t- | before_v7_06_t1_8s | 910 | Veo Lite frames 8s retry (6s refused 0cr) |
| 2026-12-10T02:12:27Z | personal | -_t- | after_v7_06_t1 | 900 | 910-900=10cr; generic 8s take trim to 6s slot |

## Reconciliation

- Work `/u/0`: 8 credits at open, never spent (below the 10-credit Veo Lite cost; brief routing rule then sent all takes to personal Pro). Work spend: **0**.
- Personal `/u/1`: 930 -> 920 (v7_03 t1, 10) -> 910 (v7_05 t1, 10; v7_06 6 s attempt refused by agent before any radios, balance verified unchanged 910, 0 spent) -> 900 (v7_06 t1 at 8 s, 10). Personal spend: **30**.
- Rows with balance `None` (2026-12-10T02:00:40Z, 02:01:12Z) were failed balance-selector reads (edit-page has no header avatar; home-panel read missed) immediately superseded by the successful project-page read of 920 at 02:01:28Z. No spend occurred between those reads.
- **total_spent = 30 credits (<= 60 cap), 1 take per beat, all Veo 3.1 Lite at a confirmed 10 credits each (confirmation text read aloud in each probe before clicking Approve; "Always approve in project" never clicked).**
