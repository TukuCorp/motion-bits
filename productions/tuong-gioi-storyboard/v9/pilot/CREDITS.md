# v9 pilot Credits ledger (v9pveo)

Hard cap: 30 credits total, <=2 takes/beat. Order: /u/0 work first while balance >=10, then /u/1 personal Pro.
Model: Veo 3.1 Lite F2V native 720p, 10 credits flat 8s. Frames-only (no @Linh).

| time_utc | account | shot_take | event | balance | running_spent | note |
|---|---|---|---|---|---|---|
| 2026-12-11T00:13:06Z | work | -_t- | before_b05_t1 | 0 | 0 | work /u/0 open read |
| 2026-12-11T00:13:31Z | personal | -_t- | before_b05_t1_personal | 910 | 0 | work u/0=0 exhausted; switch personal u/1 |
| 2026-12-11T00:14:42Z | personal | b05_t1 | approve_spend10 | - | 10 | plain Approve clicked after probe quote verified; running_spent incremented |
| 2026-12-11T00:16:12Z | personal | b05_t1 | after_b05_t1 | None | 10 | 910-900=10cr t1 personal |
| 2026-12-11T00:16:59Z | personal | -_t- | after_b05_t1 | 900 | 10 | 910-900=10cr t1 personal; home-tab read supersedes None read on edit page |
| 2026-12-11T00:18:01Z | personal | b10_t1 | approve_spend10 | - | 20 | plain Approve clicked after probe quote verified; running_spent incremented |
| 2026-12-11T00:19:52Z | personal | -_t- | after_b10_t1 | 890 | 20 | 900-890=10cr t1 personal |

## Reconciliation

- Work `/u/0`: open read **0 credits** at 00:13 UTC → below the 10-credit take price, so no take was shot there (tab closed; Google's in-page account switcher never used — switched by closing the tab and opening `/u/1` directly). Work spend: **0**.
- Personal Pro `/u/1`: 910 (open read) → 900 after `b05_t1` (**10**) → 890 after `b10_t1` (**10**). Personal spend: **20**.
- **total_spent = 20 credits (<= 30 hard cap)** = 2 paid takes × 10 cr (`b05_t1`, `b10_t1`), 1 take per beat, no retakes needed. No filter deletions, no refunds.
- The `after_b05_t1 | None` row at 00:16:12Z is a failed balance read attempted on the `/edit/` page (no account button there — v8 precedent); superseded 47 s later by the home-tab read of 900. Kept in the ledger as the audit trail of that failed read; it carries no spend.
- Every paid take's live probe was read before Approve: "generate 1 8-second video using Veo 3.1 - Lite … costing 10 credits?" `running_spent + 10 <= 30` verified before each plain **Approve**; **"Always approve in project" never clicked**. No 360p Omni; no sign-in / account-switch / 2FA / captcha prompt ever appeared.
