# Brief mbtools-s04: vet animation tools/skills on one shard

Folder: this folder (motion-bits repo root). Input: `C:/Users/tukum/Downloads/motion-bits/_mbtools/shard-04.tsv` (8 items, tab-separated, header row, first column `id`). Output: `mbtools-s04.tsv`. Throwaway files go in `_mbtools/`. Today is 2026-12-09 (ICT, UTC+7).

## Context
motion-bits makes short animated videos with agents and free/local tools (no NVIDIA GPU; Windows; Python 3, ffmpeg, Node 24, three.js in browser). Our best asset is the `papercraft` skill (`.claude/skills/papercraft/SKILL.md`, read its first 60 lines): one hand-made style, taught as a method, with browser code plus capture scripts, that makes output NOT look AI-made. The current production is a Vietnamese ink-wash (thuy mac) teaser built from still panels; its weak spot is motion: pose changes snap, in-betweens are missing, camera motion is too subtle. We want tools, libraries and agent skills that add value like papercraft does, or that fix that motion gap. Seed list came from this X post: https://x.com/0xAlhimik/status/2128500720739725401 (16 repos for non-AI-looking animation). Other agents run the same job on other shards; stay on your shard.

Out of scope: every other shard, paid-only SaaS (note it and move on), anything needing an NVIDIA GPU (note it, score fit ≤ 2), installing or running anything. Read only.

## Task
For each row: if kind=repo, vet that repo. If kind=hunt, search GitHub, X/Twitter (via search engines or nitter/fxtwitter mirrors), Hacker News, Reddit and blogs for the topic, and pick the single BEST candidate (put up to 2 runners-up in `alts`). Collect:
- `name`, `repo_url` (GitHub URL or homepage), `stars` (number, from the GitHub page or API `https://api.github.com/repos/<o>/<r>`), `last_commit` (YYYY-MM-DD), `license`
- `type`: skill | library | cli | model | shader | asset-pack | thread | other
- `what_it_adds`: one sentence, concrete (what you could make with it that we can't now)
- `local_cpu`: yes | partial | no (runs on a Windows laptop without NVIDIA GPU, free)
- `fit`: 1-5. 5 = drop-in value for our ink teaser or as a papercraft-like style skill; 3 = useful generally; 1 = irrelevant. Give the reason in `fit_why` (≤ 20 words).
- `alts`: up to 2 runners-up as `name <url>` separated by ` ; `, or `-`.

## Evidence rules
label: VERIFIED = you opened the repo/page yourself today and saw stars/date/license; PARTIAL = some fields seen; CLAIMED = only a third-party post says it; NOT FOUND = nothing good exists for that hunt (acceptable, do not invent); UNVERIFIED = could not open. `url` = page you checked, `date` = 2026-12-09.

## Hard rules
1. Never invent repos, star counts or URLs. Copy them from pages you opened.
2. Keep each field short; no tabs or newlines inside fields. Do not paste page contents.
3. Do not clone, install or run anything.

## Output format
`mbtools-s04.tsv` is a UTF-8 TSV: header row, then one row per item. Columns in this order: `id`, `label`, `url`, `date`, `name`, `repo_url`, `stars`, `last_commit`, `license`, `type`, `what_it_adds`, `local_cpu`, `fit`, `fit_why`, `alts`.

## Resume rule
Append one row per item as soon as it is done. If `mbtools-s04.tsv` exists, read its ids first and skip them; never rewrite finished rows.

## Done when
Every id in the input has exactly one row, every label is valid, every VERIFIED row has url and date, no duplicate ids. Check with a script before the last action.

## Last action (mandatory)
hc send t1d6 "mbtools-s04 finished: N rows, file mbtools-s04.tsv"
