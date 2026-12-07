# Skills shortlist: video / game / design from the skills-plugins star list

Date: 2026-12-07. Output of brief `mb-brief-skills.md` (lane: skills). Nothing was installed.

## Method

- Source list: https://github.com/stars/tukumalu/lists/skills-plugins
- List pages read: 3. Page 1 = 30 repos, page 2 = 9 repos, page 3 = empty. Page header states 39 repositories. All 39 were recorded to `_mb/skills-all.tsv` (owner/repo + one-line list description). 12 kept + 27 rejected = 39.
- Screening: list descriptions first. 14 candidates had a plausible video, game, or visual/UI design signal and their READMEs were fetched with `gh api repos/<owner>/<repo>/readme` (saved under `_mb/readmes/`). 2 of the 14 were then rejected on README evidence (anthropics/skills, haydenschmitty/floorplan); 12 kept.
- Stars and last-commit dates: one batched `gh api graphql` query for all 14 candidates (stargazerCount, default-branch committedDate). Fetch budget used: 3 list pages + 1 GraphQL + 14 READMEs + about 17 contents listings = about 35 fetches.
- Subfolder verification: `gh api repos/<owner>/<repo>/contents/...` listings for emilkowalski/skills (`skills/<name>/`), pbakaus/impeccable (`.claude/skills/impeccable`, `.opencode/skills/impeccable`, `.agent/skills/impeccable`, `.agents/skills/impeccable`), earthtojake/text-to-cad (`skills/cad`, `skills/render`, etc.), google-gemini/gemini-skills (`skills/gemini-api-cli`, etc.), ibelick/skills (paths in README links).
- Evidence labels: VERIFIED = seen in repo files via the fetched README or contents listing (URL in the per-repo block). CLAIMED = copied from the README. NOT FOUND = searched the README and did not find it; acceptable, never invented. For install steps, CLAIMED means the README names that harness/destination; UNVERIFIED means the source skill folder is verified but the destination harness folder is the brief's template (`.claude/skills/<name>/` for Claude Code, `.opencode/skills/<name>/` for OpenCode from the brief — note anatomy README confirms OpenCode also reads `.claude/skills`, see rank 6 — `.agents/skills/<name>/` for agy) applied by analogy.
- Commands are shown in POSIX shell form as in the READMEs. On Windows, read `cp -R a b` as the copy-folder equivalent.
- Scoring (for this job only: remake an animated folklore short with free/local tools): relevance 0-3, free/local 0-3, maturity 0-3 (stars + recency of last commit). Max 9.

## Ranked table

| Rank | Repo | URL | Category | Ships | Free/local | Score |
|---|---|---|---|---|---|---|
| 1 | xikhar/papercraft | https://github.com/xikhar/papercraft | video | Skill folder `skills/papercraft/` (SKILL.md) | Free/local: "everything can be made in code" | 8 (3+3+2) |
| 2 | xikhar/pixelcore | https://github.com/xikhar/pixelcore | video | Skill folder `skills/pixelcore/` (SKILL.md) + engine/scripts | Free/local: "no npm packages, bundlers or CDNs" | 8 (3+3+2) |
| 3 | emilkowalski/skills | https://github.com/emilkowalski/skills | design | Skill folders `skills/<name>/` + Claude plugin | NOT FOUND (no paid/API sentence in README) | 7 (2+2+3) |
| 4 | pbakaus/impeccable | https://github.com/pbakaus/impeccable | design | Skill folder (per-tool builds) + CLI + Claude plugin | Free/local: detector "No LLM, no API key" | 7 (1+3+3) |
| 5 | ibelick/skills | https://github.com/ibelick/skills | video | Skill folders `skills/<name>/` (SKILL.md each) | NOT FOUND (no paid/API sentence in README) | 6 (2+2+2) |
| 6 | wheresryan22/anatomy | https://github.com/wheresryan22/anatomy | design | Skill folder at repo root (SKILL.md) | Free/local: "No API keys" | 6 (1+3+2) |
| 7 | earthtojake/text-to-cad | https://github.com/earthtojake/text-to-cad | design | Skill folders `skills/<name>/` + `cad` CLI/plugin | Local workflows (no paid sentence found) | 6 (1+2+3) |
| 8 | jasonku09/grill-with-ui | https://github.com/jasonku09/grill-with-ui | design | Skill folder at repo root (SKILL.md) | Free/local: "no dependencies, no build step" | 5 (1+3+1) |
| 9 | google-gemini/gemini-skills | https://github.com/google-gemini/gemini-skills | video | Skill folders `skills/<name>/` + plugins | External Gemini API; key/billing sentence NOT FOUND in README | 4 (2+0+2) |
| 10 | bladnman/tinka | https://github.com/bladnman/tinka | design | CLI/local app (no SKILL.md) | Free/local: "free, project-local workspace" | 4 (1+3+0) |
| 11 | chongdashu/unreal-5.9-skill | https://github.com/chongdashu/unreal-5.9-skill | game | Skill folders `.claude/skills/unreal-5-9/` and `.agents/skills/unreal-5-9/` | NOT FOUND (needs Unreal Engine 5.9 Preview) | 2 (1+1+0) |
| 12 | lemiur/Game-Decompilation-Skill-For-Claude | https://github.com/lemiur/Game-Decompilation-Skill-For-Claude | game | Skill folders `.claude/skills/<name>/` (6 skills) | NOT FOUND (needs your own decomp toolchain) | 2 (0+1+1) |

Tie-breaks: papercraft above pixelcore (direct film/MP4 papercraft workflow); emilkowalski above impeccable (animation skills transfer to motion timing); ibelick above anatomy/text-to-cad (filming-software skill); anatomy above text-to-cad/emilkowalski group on free/local evidence.

## Per-repo install blocks

### 1. xikhar/papercraft — score 8 (relevance 3, free/local 3, maturity 2)

- URL: https://github.com/xikhar/papercraft
- What: Agent skill to build games, interactive scenes, web pages, animations and videos in a pop-up papercraft style, with `capture.py` rendering stills and MP4 clips.
- Ships: Claude skill folder `skills/papercraft/` containing SKILL.md (VERIFIED, README "What is inside" tree).
- Paid/free: "It uses an image generator only when you ask it to, and everything can be made in code." (VERIFIED, https://github.com/xikhar/papercraft/blob/main/README.md). Video capture needs Playwright with Chrome, and ffmpeg for video (same README).
- Stars / last commit: 3552 / 2026-11-28 (VERIFIED, GraphQL batch).
- Clone once: `git clone --depth 1 https://github.com/xikhar/papercraft.git _mb/src/papercraft`
- Claude Code (CLAIMED source `skills/papercraft/` copied into the agent skills folder, README Install; destination `.claude/skills/` is the brief template): `mkdir -p .claude/skills && cp -R _mb/src/papercraft/skills/papercraft .claude/skills/papercraft`
- OpenCode (CLAIMED, README names OpenCode as supported; destination is the brief template): `mkdir -p .opencode/skills && cp -R _mb/src/papercraft/skills/papercraft .opencode/skills/papercraft`
- agy (UNVERIFIED destination; README claims only generic Agent Skills support): `mkdir -p .agents/skills && cp -R _mb/src/papercraft/skills/papercraft .agents/skills/papercraft`
- Alternative CLAIMED in README: `npx skills add xikhar/papercraft` (project install; harness picker not specified there).

### 2. xikhar/pixelcore — score 8 (relevance 3, free/local 3, maturity 2)

- URL: https://github.com/xikhar/pixelcore
- What: Agent skill for lit, layered pixel art: games, films and seamless loops, stills, posters, UI screens and animated characters, with a bundled zero-dependency WebGL2 engine.
- Ships: Claude skill folder `skills/pixelcore/` containing SKILL.md, engine, and headless record scripts (VERIFIED, README repo-layout tree).
- Paid/free: "Nothing to install: no npm packages, bundlers or CDNs." (VERIFIED, https://github.com/xikhar/pixelcore/blob/main/README.md). Optional ffmpeg for MP4/GIF output; Node 22+ and Chrome/Chromium to run scripts (same README).
- Stars / last commit: 1037 / 2026-12-05 (VERIFIED, GraphQL batch).
- Clone once: `git clone --depth 1 https://github.com/xikhar/pixelcore.git _mb/src/pixelcore`
- Claude Code (CLAIMED, README manual install gives `~/.claude/skills/pixelcore/`; project form below): `mkdir -p .claude/skills && cp -R _mb/src/pixelcore/skills/pixelcore .claude/skills/pixelcore`
- OpenCode (UNVERIFIED destination; README says copy to your agent's skills folder): `mkdir -p .opencode/skills && cp -R _mb/src/pixelcore/skills/pixelcore .opencode/skills/pixelcore`
- agy (CLAIMED example path, README gives `.agents/skills/pixelcore/` as the example): `mkdir -p .agents/skills && cp -R _mb/src/pixelcore/skills/pixelcore .agents/skills/pixelcore`
- Alternative CLAIMED in README: `npx skills add xikhar/pixelcore` and `npx skills add xikhar/pixelcore -a claude-code`.

### 3. emilkowalski/skills — score 7 (relevance 2, free/local 2, maturity 3)

- URL: https://github.com/emilkowalski/skills
- What: Design/animation skills for better user interfaces: `animate`, `choreograph`, `review-animations`, `emil-design-eng`, easing/duration judgement (VERIFIED names in README Reference list).
- Ships: Skill folders `skills/<name>/` each with SKILL.md (VERIFIED via contents listing: `skills/animate`, `skills/animate/SKILL.md`, plus 20 more folders) and a Claude Code plugin (`.claude-plugin` at repo root).
- Paid/free: NOT FOUND — no paid, API-key, or pricing sentence in the README (searched). README install is `npx skills@latest add emilkowalski/skills` or the plugin commands below.
- Stars / last commit: 63325 / 2026-12-02 (VERIFIED, GraphQL batch).
- Clone once: `git clone --depth 1 https://github.com/emilkowalski/skills.git _mb/src/emilkowalski-skills`
- Claude Code (CLAIMED plugin commands, run inside Claude Code): `/plugin marketplace add emilkowalski/skills` then `/plugin install emil@emilkowalski`
- Claude Code manual alternative (UNVERIFIED destination; source folders VERIFIED): `mkdir -p .claude/skills && cp -R _mb/src/emilkowalski-skills/skills/animate _mb/src/emilkowalski-skills/skills/emil-design-eng _mb/src/emilkowalski-skills/skills/review-animations _mb/src/emilkowalski-skills/skills/choreograph .claude/skills/`
- OpenCode (UNVERIFIED destination; repeat the same source copy): `mkdir -p .opencode/skills && cp -R _mb/src/emilkowalski-skills/skills/animate _mb/src/emilkowalski-skills/skills/emil-design-eng _mb/src/emilkowalski-skills/skills/review-animations _mb/src/emilkowalski-skills/skills/choreograph .opencode/skills/`
- agy (UNVERIFIED destination; repeat the same source copy): `mkdir -p .agents/skills && cp -R _mb/src/emilkowalski-skills/skills/animate _mb/src/emilkowalski-skills/skills/emil-design-eng _mb/src/emilkowalski-skills/skills/review-animations _mb/src/emilkowalski-skills/skills/choreograph .agents/skills/`

### 4. pbakaus/impeccable — score 7 (relevance 1, free/local 3, maturity 3)

- URL: https://github.com/pbakaus/impeccable
- What: Design vocabulary/critique/audit for coding agents: steer wording for UI, scored critique, accessibility/performance audit, deterministic slop detector.
- Ships: Skill folder per tool build committed at repo root (VERIFIED via contents listing: `.claude/skills/impeccable`, `.opencode/skills/impeccable`, `.agent/skills/impeccable`, `.agents/skills/impeccable`), plus CLI (`npx impeccable`) and a Claude plugin.
- Paid/free: "No account needed." for install, and the detector is described as "No LLM, no API key." (VERIFIED, https://github.com/pbakaus/impeccable/blob/main/README.md).
- Stars / last commit: 123141 / 2026-12-07 (VERIFIED, GraphQL batch).
- Clone once: `git clone --depth 1 https://github.com/pbakaus/impeccable.git _mb/src/impeccable`
- Claude Code (CLAIMED manual-copy example in README: copy `.claude/skills/impeccable` into the project `.claude/skills/`): `mkdir -p .claude/skills && cp -R _mb/src/impeccable/.claude/skills/impeccable .claude/skills/impeccable`
- OpenCode (CLAIMED, README table + note: copy the skill and the command file): `mkdir -p .opencode/skills .opencode/commands && cp -R _mb/src/impeccable/.opencode/skills/impeccable .opencode/skills/impeccable && cp _mb/src/impeccable/.opencode/commands/impeccable.md .opencode/commands/impeccable.md`
- agy (CLAIMED Antigravity build is `.agent/skills/impeccable` in the README table; brief destination shown): `mkdir -p .agents/skills .agent/skills && cp -R _mb/src/impeccable/.agents/skills/impeccable .agents/skills/impeccable && cp -R _mb/src/impeccable/.agent/skills/impeccable .agent/skills/impeccable`
- Notes CLAIMED in README: manual copy skips the design hook; `npx impeccable install` installs skills plus hook and auto-detects tools. Claude plugin alternative: `/plugin marketplace add pbakaus/impeccable`, then install Impeccable from `/plugin`.

### 5. ibelick/skills — score 6 (relevance 2, free/local 2, maturity 2)

- URL: https://github.com/ibelick/skills
- What: "Making things with agents": `filming-software` (product films with camera moves and frame-by-frame rendering), `extract-taste` (turn a site, image or video into a canvas of its taste), `session-reels`, device frames, canvases, UI audits.
- Ships: Skill folders `skills/<name>/` with SKILL.md each (VERIFIED, README skills list links `skills/<name>/SKILL.md`).
- Paid/free: NOT FOUND — no paid/API-key sentence in the README (searched). Install line is `npx skills add ibelick/skills`.
- Stars / last commit: 1970 / 2026-12-04 (VERIFIED, GraphQL batch).
- Clone once: `git clone --depth 1 https://github.com/ibelick/skills.git _mb/src/ibelick-skills`
- Claude Code (UNVERIFIED destination; source folders CLAIMED in README links): `mkdir -p .claude/skills && cp -R _mb/src/ibelick-skills/skills/filming-software _mb/src/ibelick-skills/skills/extract-taste _mb/src/ibelick-skills/skills/session-reels .claude/skills/`
- OpenCode (UNVERIFIED destination; repeat the same source copy): `mkdir -p .opencode/skills && cp -R _mb/src/ibelick-skills/skills/filming-software _mb/src/ibelick-skills/skills/extract-taste _mb/src/ibelick-skills/skills/session-reels .opencode/skills/`
- agy (UNVERIFIED destination; repeat the same source copy): `mkdir -p .agents/skills && cp -R _mb/src/ibelick-skills/skills/filming-software _mb/src/ibelick-skills/skills/extract-taste _mb/src/ibelick-skills/skills/session-reels .agents/skills/`
- Alternative CLAIMED in README: `npx skills add ibelick/skills` (harness picker unspecified there).

### 6. wheresryan22/anatomy — score 6 (relevance 1, free/local 3, maturity 2)

- URL: https://github.com/wheresryan22/anatomy
- What: Skill that explains an idea by building it as a working isometric object figure in SVG/WebGL/3D, with a framed card, live readout and eased motion.
- Ships: Claude skill folder at repo root with SKILL.md ("This repository is that folder", VERIFIED in README Install).
- Paid/free: "No API keys and nothing to `npm install`: the kit uses only Node's built-in modules." (VERIFIED, https://github.com/wheresryan22/anatomy/blob/main/README.md).
- Stars / last commit: 30662 / 2026-10-18 (VERIFIED, GraphQL batch, default branch).
- Claude Code (CLAIMED, README install table: project git clone into `.claude/skills/anatomy`): `git clone https://github.com/wheresryan22/anatomy.git .claude/skills/anatomy`
- OpenCode (CLAIMED, README: project install to `.opencode/skills/anatomy`, and "OpenCode also reads the Claude Code and `.agents` folders"): `git clone https://github.com/wheresryan22/anatomy.git .opencode/skills/anatomy`
- agy (CLAIMED, README table: project install for Antigravity is `.agents/skills/anatomy`): `git clone https://github.com/wheresryan22/anatomy.git .agents/skills/anatomy`
- Alternative CLAIMED in README: `npx skills add wheresryan22/anatomy` with `-a claude-code` / `-a antigravity` / `-a opencode` harness flags.

### 7. earthtojake/text-to-cad — score 6 (relevance 1, free/local 2, maturity 3)

- URL: https://github.com/earthtojake/text-to-cad
- What: Design physical products with AI; parts/assemblies as Python (build123d) exported to STEP/STL/GLB, plus a `render` skill for photoreal stills, turntables and films of a model with Blender. Tangential to a folklore short except as a possible 3D-asset/render route.
- Ships: Skill folders `skills/<name>/` (VERIFIED via contents listing: cad, render, fea, pcb, print3d, engineering-drawing, robot-simulation, sendcutsend) plus the `cad` CLI/plugin installed per agent app.
- Paid/free: "gives your agent local workflows to generate 3D models" (VERIFIED, https://github.com/earthtojake/text-to-cad/blob/main/README.md). No paid/API sentence found in README.
- Stars / last commit: 28235 / 2026-12-07 (VERIFIED, GraphQL batch).
- Clone once: `git clone --depth 1 https://github.com/earthtojake/text-to-cad.git _mb/src/text-to-cad`
- Claude Code (CLAIMED support/installer finds Claude Code and installs the plugin with that app's own command; exact per-app manual step is in `docs/install.md`, NOT FOUND in the main README — project-copy form is UNVERIFIED): `mkdir -p .claude/skills && cp -R _mb/src/text-to-cad/skills/cad _mb/src/text-to-cad/skills/render .claude/skills/`
- OpenCode (CLAIMED support: README lists OpenCode among works; project-copy destination UNVERIFIED): `mkdir -p .opencode/skills && cp -R _mb/src/text-to-cad/skills/cad _mb/src/text-to-cad/skills/render .opencode/skills/`
- agy (CLAIMED support: README lists Antigravity among works and the repo root has `.antigravity-plugin`; project-copy destination UNVERIFIED): `mkdir -p .agents/skills && cp -R _mb/src/text-to-cad/skills/cad _mb/src/text-to-cad/skills/render .agents/skills/`
- Alternative CLAIMED in README (machine-wide installer, not project-local): `curl -fsSL https://texttocad.dev/install.sh | sh` (macOS/Linux) or the PowerShell equivalent on that page.

### 8. jasonku09/grill-with-ui — score 5 (relevance 1, free/local 3, maturity 1)

- URL: https://github.com/jasonku09/grill-with-ui
- What: Moves a "grilling" design interview onto a local browser page of question cards; ends by writing an exhaustive design doc, with an optional Visualize prototype drawing.
- Ships: Skill folder at repo root (SKILL.md plus one Node script and one HTML page; VERIFIED in README Install).
- Paid/free: "no dependencies, no build step" and "Node 20 or newer is the only requirement" (VERIFIED, https://github.com/jasonku09/grill-with-ui/blob/main/README.md).
- Stars / last commit: 607 / 2026-10-22 (VERIFIED, GraphQL batch default-branch committedDate; pushedAt was 2026-12-03).
- Claude Code (CLAIMED, README table gives project folder `.claude/skills/`): `git clone https://github.com/jasonku09/grill-with-ui.git .claude/skills/grill-with-ui`
- OpenCode (UNVERIFIED destination; README table lists only named agents plus "Any other agent that reads SKILL.md"): `git clone https://github.com/jasonku09/grill-with-ui.git .opencode/skills/grill-with-ui`
- agy (UNVERIFIED destination; Antigravity/agy is not in the README table): `git clone https://github.com/jasonku09/grill-with-ui.git .agents/skills/grill-with-ui`

### 9. google-gemini/gemini-skills — score 4 (relevance 2, free/local 0, maturity 2)

- URL: https://github.com/google-gemini/gemini-skills
- What: Skills for building apps with the Gemini API, including `gemini-api-cli` (image, TTS, music, video generation) and `gemini-omni-flash-api` (generative AI video, video editing, first/last-frame transitions). Directly video-relevant, but API-based, so it fails the free/local constraint for job 1.
- Ships: Skill folders `skills/<name>/` (VERIFIED via contents listing: gemini-api-dev, gemini-api-cli, gemini-live-api-dev, gemini-omni-flash-api) plus plugins (root `plugin.json`, `.claude-plugin/`).
- Paid/free: NOT FOUND — no API-key, billing, or pricing sentence in the README (searched). The README describes Gemini API skills; any key/cost sentence is absent there.
- Stars / last commit: 5124 / 2026-12-03 (VERIFIED, GraphQL batch).
- Clone once: `git clone --depth 1 https://github.com/google-gemini/gemini-skills.git _mb/src/gemini-skills`
- Claude Code (CLAIMED plugin commands, run inside Claude Code): `/plugin marketplace add google-gemini/gemini-skills` then `/plugin install gemini-skills@gemini-skills`
- OpenCode (UNVERIFIED destination; source folders VERIFIED): `mkdir -p .opencode/skills && cp -R _mb/src/gemini-skills/skills/gemini-api-cli _mb/src/gemini-skills/skills/gemini-omni-flash-api .opencode/skills/`
- agy (CLAIMED, README Antigravity section): `agy plugin install https://github.com/google-gemini/gemini-skills`
- Alternative CLAIMED in README: `npx skills add google-gemini/gemini-skills --skill gemini-api-cli`.

### 10. bladnman/tinka — score 4 (relevance 1, free/local 3, maturity 0)

- URL: https://github.com/bladnman/tinka
- What: A free, local canvas for trying designs with an AI agent: boards holding notes, HTML, images, videos and documents for design rounds and comparisons.
- Ships: CLI/local Node app, not a skill folder. README states "No separate agent skill is required." and "No agent skill is required." Projects are set up with an installer script that writes `tinka/`, `AGENTS.md` and `TINKA.md` (VERIFIED, https://github.com/bladnman/tinka/blob/main/README.md).
- Paid/free: "free, project-local workspace" and "binds only to 127.0.0.1" (VERIFIED, same README). Caveat in README: managed start/stop uses `ps`, so use macOS or Linux.
- Stars / last commit: 5 / 2026-12-06 (VERIFIED, GraphQL batch).
- Claude Code (CLAIMED harness-agnostic setup; do not copy into a skills folder — there is no SKILL.md): `node /absolute/path/tinka-install.mjs --project /absolute/path/to/project --label motion-bits` then `node /absolute/path/to/project/tinka/app/cli.mjs start --config /absolute/path/to/project/tinka/local/config.json`
- OpenCode (CLAIMED same harness-agnostic setup; the agent reads the generated `AGENTS.md`/`TINKA.md` sections): `node /absolute/path/tinka-install.mjs --project /absolute/path/to/project --label motion-bits` then `node /absolute/path/to/project/tinka/app/cli.mjs start --config /absolute/path/to/project/tinka/local/config.json`
- agy (CLAIMED same harness-agnostic setup): `node /absolute/path/tinka-install.mjs --project /absolute/path/to/project --label motion-bits` then `node /absolute/path/to/project/tinka/app/cli.mjs start --config /absolute/path/to/project/tinka/local/config.json`
- Source-checkout alternative CLAIMED in README: clone the repo and run `node cli.mjs` directly, or `node cli.mjs project init --project /absolute/target-project`. The installer script itself is downloaded from the repo's releases page (README Manual setup).

### 11. chongdashu/unreal-5.9-skill — score 2 (relevance 1, free/local 1, maturity 0)

- URL: https://github.com/chongdashu/unreal-5.9-skill
- What: Agent skill with field lessons for building and shipping a game with Unreal Engine 5.9 Preview over the engine's built-in MCP server (setup, editor Python, testable game loop, packaging).
- Ships: Skill folders `.claude/skills/unreal-5-9/` and `.agents/skills/unreal-5-9/` (same files, byte for byte; VERIFIED in README "What's here" table).
- Paid/free: NOT FOUND — no paid/API sentence in README. Requirement quoted: "Unreal Engine 5.9 Preview with the `ModelContextProtocol`, `AllToolsets` and `PythonScriptPlugin` plugins enabled" (VERIFIED, https://github.com/chongdashu/unreal-5.9-skill/blob/main/README.md). Shell helpers are macOS-only per README.
- Stars / last commit: 23 / 2026-11-20 (VERIFIED, GraphQL batch).
- Clone once: `git clone --depth 1 https://github.com/chongdashu/unreal-5.9-skill.git _mb/src/unreal-5-9-skill`
- Claude Code (CLAIMED, README Install copy commands): `mkdir -p .claude/skills && cp -R _mb/src/unreal-5-9-skill/.claude/skills/unreal-5-9 .claude/skills/unreal-5-9`
- OpenCode (UNVERIFIED destination; source folder VERIFIED): `mkdir -p .opencode/skills && cp -R _mb/src/unreal-5-9-skill/.claude/skills/unreal-5-9 .opencode/skills/unreal-5-9`
- agy (CLAIMED `.agents/skills` path in README for "Codex and other agents that read .agents/skills"; agy itself not named): `mkdir -p .agents/skills && cp -R _mb/src/unreal-5-9-skill/.agents/skills/unreal-5-9 .agents/skills/unreal-5-9`

### 12. lemiur/Game-Decompilation-Skill-For-Claude — score 2 (relevance 0, free/local 1, maturity 1)

- URL: https://github.com/lemiur/Game-Decompilation-Skill-For-Claude
- What: Skills for building a byte-matching decompilation of an existing retro game (matcher, wall-identifier, helper-recovery, permute, decomp-code-rules, orchestrator). Game-related but reverse-engineering existing games, not making new ones; kept only as a low-ranked game entry.
- Ships: Skill folders `.claude/skills/matcher/`, `wall-identifier/`, `helper-recovery/`, `permute/`, `decomp-code-rules/`, `orchestrator/` (VERIFIED, README skills table).
- Paid/free: NOT FOUND — no paid/API sentence in README. Requirement quoted: "The skills assume you already have a matching-decomp toolchain. They don't provide one." (VERIFIED, https://github.com/lemiur/Game-Decompilation-Skill-For-Claude/blob/main/README.md).
- Stars / last commit: 266 / 2026-11-21 (VERIFIED, GraphQL batch).
- Clone once: `git clone --depth 1 https://github.com/lemiur/Game-Decompilation-Skill-For-Claude.git _mb/src/game-decomp-skill`
- Claude Code (CLAIMED, README Installation: copy the `.claude/skills/` directory into the project): `mkdir -p .claude/skills && cp -R _mb/src/game-decomp-skill/.claude/skills/matcher _mb/src/game-decomp-skill/.claude/skills/wall-identifier _mb/src/game-decomp-skill/.claude/skills/helper-recovery _mb/src/game-decomp-skill/.claude/skills/permute _mb/src/game-decomp-skill/.claude/skills/decomp-code-rules _mb/src/game-decomp-skill/.claude/skills/orchestrator .claude/skills/`
- OpenCode (UNVERIFIED destination; source folders VERIFIED): `mkdir -p .opencode/skills && cp -R _mb/src/game-decomp-skill/.claude/skills/matcher _mb/src/game-decomp-skill/.claude/skills/wall-identifier _mb/src/game-decomp-skill/.claude/skills/helper-recovery _mb/src/game-decomp-skill/.claude/skills/permute _mb/src/game-decomp-skill/.claude/skills/decomp-code-rules _mb/src/game-decomp-skill/.claude/skills/orchestrator .opencode/skills/`
- agy (UNVERIFIED destination; source folders VERIFIED): `mkdir -p .agents/skills && cp -R _mb/src/game-decomp-skill/.claude/skills/matcher _mb/src/game-decomp-skill/.claude/skills/wall-identifier _mb/src/game-decomp-skill/.claude/skills/helper-recovery _mb/src/game-decomp-skill/.claude/skills/permute _mb/src/game-decomp-skill/.claude/skills/decomp-code-rules _mb/src/game-decomp-skill/.claude/skills/orchestrator .agents/skills/`

## Repos rejected (27, one line each)

- mattpocock/skills — engineering skills collection, no video/game/design focus in list description.
- anthropics/skills — general demonstration/example skill collection (documents, enterprise, dev topics); README checked, creative/design sub-skills not individually evaluated within budget.
- Imbad0202/academic-research-skills — academic research-to-paper pipeline, not video/game/design production.
- obra/superpowers — software-development/agentic workflow framework, not media or UI design.
- addyosmani/agent-skills — production engineering skills for coding agents, generic.
- anthropics/financial-services — financial-services plugins; no video/game/design signal in list entry.
- robonuggets/gauntlet-loop — agent quality-bar/builder-critic loop prompt workflow, generic.
- cursor/plugins — Cursor plugin specification and directory, generic.
- openai/plugins — OpenAI plugin directory, generic.
- humanlayer/skills — no description on the list page; no video/game/design signal found.
- EveryInc/compound-engineering-plugin — compound engineering workflow plugin, generic software process.
- kunchenguid/kun — principal-engineer workflow/guidance collection, generic.
- danyuchn/asd-ste100-skill — Simplified Technical English rewriting skill, text-only.
- anthropics/claude-plugins-official — Anthropic-managed plugin directory, generic; individual plugins not evaluated.
- anthropics/knowledge-work-plugins — plugins for knowledge workers in Claude Cowork, not video/game/UI production.
- janestreet/agent_skills — generic agent skills; no video/game/design signal in list entry.
- EveryInc/compound-knowledge-plugin — knowledge-work brainstorm/plan/review workflows, generic.
- cloudflare/security-audit-skill — security auditing skill, not relevant.
- obsidianmd/obsidian-skills — teaches the agent to use the Obsidian note app, not media/UI production.
- kunchenguid/backpass — trains AGENTS.md files, generic agent-config tooling.
- EveryInc/compound-writing — writing-workflow architecture proposal, generic.
- kunchenguid/vision — mines repo history to draft a vision document with a review board; documentation process, not visual/UI/video production.
- t3dotgg/tstack — author's everyday agent skills, generic by list description.
- letitbk/claude-academic-setup — beginner academic-researcher setup for Claude Code/Codex, not relevant.
- haydenschmitty/floorplan — README checked: draws interactive maps of existing codebases/apps; codebase comprehension, not video/game/UI design production.
- factory-dexhorthy/humanlayer-skills — no description on the list page; no video/game/design signal found.
- vtrivedy/skills — generic "skills to help agents do better work"; no video/game/design signal in list entry.

## Gaps

- No ffmpeg-, Remotion-, TTS-, music-, or subtitle-specific skill repo is on this list (NOT FOUND). Closest video tooling among kept repos: papercraft `capture.py` (MP4, needs ffmpeg for video), pixelcore `record` (MP4/GIF, ffmpeg optional), ibelick `filming-software`, and gemini-skills video/TTS/music (paid API). Subtitle/TTS/music for the folklore remake must come from elsewhere or be procedural (papercraft ships procedural paper sound/music assets per its README).
- anthropics/skills contains creative/design example sub-skills (README: "creative applications (art, music, design)"), but individual sub-skills were not fetched/evaluated within budget; it was rejected as a whole-repo collection. The plugin directories (anthropics/claude-plugins-official, cursor/plugins, openai/plugins) were likewise not browsed inside; they may contain design/video plugins (NOT FOUND within budget).
- earthtojake/text-to-cad: exact per-app manual project-local install lives in `docs/install.md`, which was not fetched; the main README's installer is machine-wide auto-detect, so the project-copy commands above are UNVERIFIED.
- bladnman/tinka: README says managed start/stop uses `ps`, "so use macOS or Linux" — on this Windows project the managed start/stop path may not work as-is.
- chongdashu/unreal-5.9-skill: shell helpers are macOS-only and everything was run on macOS except the Windows package (README); relevance to a Windows/free-local setup is low.
- google-gemini/gemini-skills: no API-key/billing sentence exists in the README (NOT FOUND), so its paid status is inferred only from it being Gemini API skills — treat free/local score 0 as a judgement, not a README quote.
- Install commands in this file are paper instructions only; nothing was installed, cloned into skill folders, or tested in any harness (out of scope for this lane). CLAIMED/UNVERIFIED labels must be re-checked at install time.
- Stars and last-commit dates are as fetched on 2026-12-07 from the default branch; list-page "Updated" dates and pushedAt can differ from the last-commit date (noted for grill-with-ui).
