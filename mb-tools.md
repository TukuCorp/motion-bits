# Tools shortlist — video / game / design tools from the "tool" star list

Date: 2026-12-07. Source list: https://github.com/stars/tukumalu/lists/tool
Full list recorded in `_mb/tools-all.tsv` (40 repos). Extraction notes in `_mb/kept-summary.txt`.

## Method

- Read the list web pages with webfetch: page 1 showed 30 repos under a "40 repositories" header, page 2 showed the remaining 10, and page 3 showed no repo rows. **3 list pages read, 2 with content, 40 repos total** — matches the header count.
- Screened all 40 list descriptions against the brief's categories (video creation/editing incl. ffmpeg/Remotion/motion/animation/AI media/TTS-voice/music/subtitles, game making, visual/UI design). 9 candidates were deep-checked; 1 (`js13kGames/games`, see Rejected) was dropped for having no installable tool surface, leaving **8 kept**.
- For each candidate, extracted with a script (`_mb/fetch_kept.py`, `gh api`): repo metadata (stars, pushed_at, description, license), latest commit (`commits?per_page=1`), raw README, and a filtered git tree (SKILL.md / marketplace / plugin / MCP paths). Raw READMEs saved under `_mb/readme-*.md`. Fetch count: 3 list pages + 36 `gh api` calls (9 candidates × 4) ≈ 39, at the brief's budget; no further deepening after that.
- Local installed-state checks run 2026-12-07 (`_mb/check_installed.py` plus direct shell checks): `where <cmd>`, `pip show`, `npm ls -g --depth=0`, `node --version`, `python --version`, `ffmpeg -version`, `Test-Path` for Resolve and project folders. Results are stated per repo.
- Labels: **VERIFIED** = seen in repo files via `gh api` (URL given) or run locally on this machine; **CLAIMED** = asserted by the README, not run here (nothing was installed — out of scope); **UNVERIFIED** = my adaptation or guess (chiefly per-harness wiring targets); **NOT FOUND** = not present in the README/files checked.
- Scoring (brief task 5): 0–3 each on relevance to "remake an animated folklore short with free/local tools", free/local, maturity (stars + recency). Free/local is scored for the recommended local/no-paid-key path; optional paid surfaces are quoted per repo and docked only where a paid host/harness gates the tool itself (DaVinci Resolve Studio gating; Claude Code dependency). Ties broken by relevance, then directness to the folklore workflow. Note the formula rewards mature free peripheral tools: for the actual edit assembly, look at ranks 1, 4 and 5 regardless of rank order.

Local baseline (VERIFIED 2026-12-07): Node v24.12.0, Python 3.14.2, ffmpeg/ffprobe 8.1.1 (WinGet Gyan build), git and gh on PATH; `claude`, `opencode`, `agy`, `hermes` (v0.23.1) all on PATH. No `.claude/skills`, `.opencode/skills`, `.agents/skills`, `tools/`, `.venv/`, `node_modules/`, `.mcp.json` or `opencode.json` exists in this project yet.

## Ranked table

| Rank | Repo | URL | Category | Ships | Free/local | Score |
|---|---|---|---|---|---|---|
| 1 | heygen-com/hyperframes | https://github.com/heygen-com/hyperframes | video | 9 skills (SKILL.md), Claude plugin, CLI (`npx hyperframes`), hosted MCP connector (beta) | Free local CLI render; optional paid Studio/HeyGen surfaces | 9 (3 relevance + 3 free/local + 3 maturity) |
| 2 | yt-dlp/yt-dlp | https://github.com/yt-dlp/yt-dlp | video | CLI binary / pip package | Free local, already installed | 7 (1 + 3 + 3) |
| 3 | pbakaus/impeccable | https://github.com/pbakaus/impeccable | design | Skill folder (SKILL.md) + detector CLI, Claude plugin | Free local, no API key | 7 (1 + 3 + 3) |
| 4 | samuelgursky/davinci-resolve-mcp | https://github.com/samuelgursky/davinci-resolve-mcp | video | MCP server (Python + Node advanced), skills, Claude plugin/marketplace | MCP free/local; Resolve Studio gating applies | 6 (3 + 1 + 2) |
| 5 | tonbistudio/sous-chef | https://github.com/tonbistudio/sous-chef | video | Desktop editor, MCP server (stdio), Hermes plugin + skill | Local editor free; agent features need separate Hermes | 6 (2 + 3 + 1) |
| 6 | anomalyco/hex | https://github.com/anomalyco/hex | video (voice) | Desktop dictation app + CLI, built-in MCP server, 2 skills | Local transcription, no API key; already installed | 6 (1 + 3 + 2) |
| 7 | kunchenguid/lavish-axi | https://github.com/kunchenguid/lavish-axi | design | Skill, CLI (`npx -y lavish-axi`), agent plugin, session hooks | Local-first CLI; already installed globally | 6 (1 + 3 + 2) |
| 8 | Donchitos/Claude-Code-Game-Studios | https://github.com/Donchitos/Claude-Code-Game-Studios | game | Claude skill/agent template (75 skills, 49 agents) | Template free; requires Claude Code harness | 5 (0 + 2 + 3) |

Folklore-short pick: HyperFrames (rank 1) is the only list tool that both remakes a video (`/reverse-any-video` skill) and renders locally for free. yt-dlp (already installed) covers source/subtitle acquisition for teardown. Sous-Chef or DaVinci+Resolve are optional assembly/edit layers. Rank 8 scores last *for this job only* (relevance 0 to a video remake); it is the strongest game-making entry for later.

## Per-repo blocks

### Rank 1 — heygen-com/hyperframes (video)

- URL: https://github.com/heygen-com/hyperframes
- What it does (1 line): Turns HTML/CSS/JS and seekable animations into deterministic MP4 video, with agent skills for the full plan-write-preview-render loop and a `/reverse-any-video` skill that rebuilds a video file as an editable project (VERIFIED, README).
- Ships: 9 published skills as SKILL.md folders plus a CLI (`npx hyperframes`), a Claude Code plugin (`.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json` — VERIFIED in tree), and a hosted MCP connector in beta (README table row "Claude, ChatGPT or Grok (beta)", VERIFIED). No local MCP server found — NOT FOUND.
- Paid APIs: Local CLI path needs no paid key. README: "Underneath, HyperFrames is a free, open-source framework (Apache 2.0) for turning HTML, CSS, JavaScript, media and seekable animations into deterministic MP4 videos. Use it locally with the CLI" and "Open source: Apache 2.0 license, with no per-render fees or commercial-use thresholds." Optional paid surfaces, quoted: "The HyperFrames Studio app has a free plan. Pro ($25 a month) adds top video, image, voice and music models (HeyGen Video 1, Seedance 2.5, Lyria 3 Pro and more)"; the `/media-use` skill gets media "with HeyGen or free local tools".
- Stars / last commit: 96,774 stars; last commit 2026-12-07 (VERIFIED via `gh api`).
- Already installed here: NOT FOUND — `where hyperframes` returned no path and `npm ls -g` shows no hyperframes package (VERIFIED 2026-12-07). Prerequisites present: Node v24.12.0 (README requires 22.19+), ffmpeg 8.1.1, npx (all VERIFIED locally).
- Install, Windows 11, project-local:
  - CLAIMED: `npx skills add heygen-com/hyperframes` from the video project directory (pick "Core Skills").
  - CLAIMED: `npx hyperframes skills update` — no-picker install of exactly the core skill set, from the release tag matching the CLI.
  - CLAIMED: `npx hyperframes init my-video`, then from that folder `npx hyperframes preview` and `npx hyperframes render` (README "By hand, with the CLI"; Requirements: "Node.js 22.19+ and FFmpeg").
- Harness wiring:
  - Claude: CLAIMED `claude plugin marketplace add heygen-com/hyperframes` and CLAIMED `claude plugin install hyperframes@hyperframes`. UNVERIFIED: the `npx skills add` route landing the skill folders under project `.claude/skills/`.
  - OpenCode: CLAIMED — README section "Standalone skills (including OpenCode)" covers OpenCode installs. UNVERIFIED: exact target `.opencode/skills/` when running the skills installer from the project root.
  - agy: NOT FOUND — README names no agy/Antigravity route. UNVERIFIED: copy the published skill folders into project `.agents/skills/` and check agy lists them (repo tree does contain `.agents/skills/*/SKILL.md` internal skills — VERIFIED — but those are the repo-internal set, excluded from the published core set).
- Score: relevance 3 (`/reverse-any-video` is literally "Remake a video you love"), free/local 3 (local CLI, no per-render fees), maturity 3 (96,774 stars, commit today) = **9**.

### Rank 2 — yt-dlp/yt-dlp (video)

- URL: https://github.com/yt-dlp/yt-dlp
- What it does (1 line): Feature-rich command-line audio/video downloader ("support for thousands of sites"), with subtitle, thumbnail, metadata and audio-extraction options (VERIFIED, README).
- Ships: CLI only — Windows standalone `yt-dlp.exe`, other binaries, or the `yt-dlp` pip package (VERIFIED, README RELEASE FILES). No skill folder, MCP server or agent plugin — NOT FOUND (its "plugins" are extractor plugins, not agent integrations).
- Paid APIs: None for the tool itself; README installation is binary/pip with no key requirement stated — NOT FOUND any paid key/API requirement in the README installation section. (Some sites may demand account cookies; that is site-side, not stated in the install section.)
- Stars / last commit: 213,481 stars; last commit 2026-12-06 (VERIFIED via `gh api`).
- Already installed here: YES — global pip install, version 2026.10.26 in Python 3.14 site-packages, and `where yt-dlp` finds it (VERIFIED 2026-12-07). Nothing to install unless a project-local copy is wanted.
- Install, Windows 11, project-local (optional; global already present):
  - CLAIMED: download `yt-dlp.exe` ("Windows (Win10+) standalone x64 binary (recommended for Windows)") from the README release-files link into a project `tools\yt-dlp\` folder (folder choice UNVERIFIED, mine).
  - UNVERIFIED: `tools\yt-dlp\yt-dlp.exe --version` to sanity-check the portable copy.
  - CLAIMED: `pip install yt-dlp` remains the README's pip route ("You can install yt-dlp using the binaries, pip or one using a third-party package manager") if a venv copy is preferred.
- Harness wiring:
  - Claude / OpenCode / agy: NOT FOUND — no skill, MCP or plugin wiring in the README for any harness. UNVERIFIED: all three harnesses simply shell-call the already-installed `yt-dlp` binary; README-verified flags include `--write-subs`, `--write-thumbnail` and `-x/--extract-audio` (VERIFIED in README usage section).
- Score: relevance 1 (acquisition/subtitles for teardown, not creation), free/local 3, maturity 3 (213,481 stars, commit 2026-12-06) = **7**.

### Rank 3 — pbakaus/impeccable (design)

- URL: https://github.com/pbakaus/impeccable
- What it does (1 line): Design vocabulary/skill pack for coding agents (24 commands: steer, critique, audit, polish, live-edit) plus a deterministic slop-detector CLI (VERIFIED, README).
- Ships: Skill folder with SKILL.md per tool build (tree VERIFIED: `.claude/`, `.opencode/`, `.agents/`, `.agent/` builds committed at repo root), detector CLI (`npx impeccable detect`), Claude Code plugin route. No MCP server — NOT FOUND.
- Paid APIs: None. Quoted: "It installs the skills for your coding tools. No account needed." and "A slop detector. 62 deterministic rules flag the tells above... No LLM, no API key."
- Stars / last commit: 123,141 stars; last commit 2026-12-07 (VERIFIED via `gh api`).
- Already installed here: NOT FOUND — absent from `npm ls -g` output (VERIFIED 2026-12-07) and no project skill folders exist yet.
- Install, Windows 11, project-local:
  - CLAIMED: `npx impeccable install` from the project root; README: "The installer detects your coding tools, asks whether to install for this project or globally, and offers the design hook... Accept the hook." Choose project scope.
  - CLAIMED: scripted form `npx impeccable install --providers=claude,codex,cursor --scope=project` (README documents `--providers=` and `--scope=project|global` flags; which provider tokens map to OpenCode/agy is UNVERIFIED — check the installer's own prompts/help first).
  - CLAIMED (manual, no Node): copy `skills/impeccable` from the per-tool repo folder into the project — README table gives Claude Code `.claude/`, OpenCode `.opencode/`, Codex/Replit `.agents/`, Google Antigravity `.agent/` (VERIFIED in README), with the example `cp -r .claude/skills/impeccable your-project/.claude/skills/` (bash syntax; PowerShell equivalent UNVERIFIED).
- Harness wiring:
  - Claude: CLAIMED `npx impeccable install` project scope, or CLAIMED `/plugin marketplace add pbakaus/impeccable` then install Impeccable from `/plugin` (README). Then CLAIMED `/impeccable init` once per project.
  - OpenCode: CLAIMED manual copy from the repo's `.opencode/` build (README table, VERIFIED), plus CLAIMED: also copy `.opencode/commands/impeccable.md` into project `.opencode/commands/` "to provide /impeccable", and the installer route (README lists OpenCode among supported tools).
  - agy: CLAIMED Antigravity build lives in repo `.agent/` with global folder `~/.gemini/config/skills/` (README table, VERIFIED). UNVERIFIED: copying that build (or `.agents/skills/impeccable`, tree-VERIFIED) into this project's `.agents/skills/` per the brief's agy convention — README states no `.agents/` path for Antigravity.
- Score: relevance 1 (steers the HTML/CSS look of HyperFrames compositions and any web/game UI; not a video tool), free/local 3 ("No LLM, no API key"), maturity 3 (123,141 stars, commit today) = **7**.

### Rank 4 — samuelgursky/davinci-resolve-mcp (video)

- URL: https://github.com/samuelgursky/davinci-resolve-mcp
- What it does (1 line): MCP server that lets AI assistants control DaVinci Resolve (edit, media pool, color, Fusion, audio, delivery) through the official Scripting API, plus guarded workflow helpers (VERIFIED, README).
- Ships: MCP server (Python `src/server.py`, 37 tools / 390 full mode, plus optional Node advanced server — VERIFIED, README), domain SKILL.md folders under `.agents/skills/` and `.claude/skills/` (tree VERIFIED), Claude Code plugin marketplace (`.claude-plugin/marketplace.json`, VERIFIED).
- Paid APIs: The MCP itself is MIT/local, but the host app is gated. Quoted requirements: "DaVinci Resolve 18.5+ on macOS, Windows, or Linux. Studio supports external scripting directly. The free edition does not — Blackmagic gates external scripting to Studio — but it is still reachable through the in-app bridge". The free-edition bridge is version-fragile: README says "treat the bridge as a 21.0.x path until that is measured" because "Resolve 21.1 moved Python scripting to Studio."
- Stars / last commit: 4,628 stars; last commit 2026-12-07 (VERIFIED via `gh api`).
- Already installed here: NOT FOUND — Resolve absent (`where Resolve` no path; standard `C:\Program Files\Blackmagic Design\...` paths do not exist, VERIFIED), `pip show davinci-resolve-mcp` NOT FOUND (VERIFIED). Local Python is 3.14.2 (VERIFIED); README says Python 3.10+ with "3.10-3.12 is the lowest-risk range" (CLAIMED).
- Install, Windows 11, project-local:
  - CLAIMED: `npx davinci-resolve-mcp setup` (README Quick Start; set Resolve Preferences > General > External scripting to Local first, for Studio).
  - CLAIMED: source route `git clone https://github.com/samuelgursky/davinci-resolve-mcp.git` then `python install.py`.
  - UNVERIFIED: cloning instead into `tools\davinci-resolve-mcp\` and making a project venv there with a Python 3.12 interpreter (README venv examples are macOS-style `venv/bin/python`; a 3.12 interpreter is not confirmed present on this machine — default python here is 3.14.2).
  - CLAIMED (free edition only): `python scripts/install_resolve_bridge.py`, then Workspace > Scripts > resolve_bridge inside Resolve.
- Harness wiring:
  - Claude: CLAIMED `claude plugin marketplace add samuelgursky/davinci-resolve-mcp` and `claude plugin install davinci-resolve-mcp@davinci-resolve-mcp`; README: "Tested install clients: Claude Code and Codex."
  - OpenCode: NOT FOUND in README (no OpenCode-specific config). UNVERIFIED: add an MCP entry to project `opencode.json` adapting the README's generic snippet `"davinci-resolve": { "command": "<python>", "args": ["<path>/src/server.py"] }` plus optionally `"davinci-resolve-advanced": { "command": "node", "args": ["<path>/bin/davinci-resolve-advanced-mcp.mjs"] }`.
  - agy: NOT FOUND in README. UNVERIFIED: same generic MCP entry wherever agy reads MCP config, and/or copy repo `.agents/skills/resolve-*` folders (tree VERIFIED) into project `.agents/skills/`.
- Score: relevance 3 (full video edit/color/Fusion control for assembly), free/local 1 (external scripting gated to paid Studio; free bridge fragile), maturity 2 (4,628 stars but commit today) = **6**.

### Rank 5 — tonbistudio/sous-chef (video)

- URL: https://github.com/tonbistudio/sous-chef
- What it does (1 line): Local video editor where an AI agent does transcript cuts, zooms, captions and HTML motion graphics (via HyperFrames), with a manual timeline and ffmpeg export (VERIFIED, README).
- Ships: Desktop app (Electron), stdio MCP server package (`packages/mcp`: project, transcript, edit_apply, suggest, frame_get, history, render, library, publish — VERIFIED, README), Hermes plugin with a `video-editing` SKILL.md (tree VERIFIED). No Claude/OpenCode/agy skill folder — NOT FOUND.
- Paid APIs: Local-first. Quoted: "Everything runs on your computer." and, for agent features, Hermes must be "installed and on PATH (the editor runs `hermes chat`; it stores no model keys itself). The manual editor works without it." Transcription needs a separate Python 3.11 + WhisperX sidecar (CLAIMED, README Requirements).
- Stars / last commit: 53 stars; last commit 2026-12-04 (VERIFIED via `gh api`). README self-describes as "Status: v1... expect rough edges" and "Built for long-form screen recordings (tutorials, demos)".
- Already installed here: Hermes Agent v0.23.1 IS present (VERIFIED `hermes --version`). Sous-Chef itself: no `tools\sous-chef` folder and no project `node_modules` (VERIFIED); `pip show whisperx` NOT FOUND (VERIFIED) — the transcription sidecar is missing. `where sous-chef` returned no path (VERIFIED 2026-12-07).
- Install, Windows 11, project-local:
  - CLAIMED: Windows installer `Sous-Chef-Setup.exe` from the latest GitHub release (global installer, not project-local; README notes it is not code-signed yet).
  - CLAIMED: run from source with `npm install`, `npm run build`, `npm run desktop` at the repo root (README "Run it"; requires Node.js 22+ and ffmpeg/ffprobe on PATH — both present here, VERIFIED).
  - UNVERIFIED: cloning into project `tools\sous-chef\` so the source build stays project-local.
- Harness wiring:
  - Claude / OpenCode / agy: NOT FOUND — README documents no config for these harnesses, and the exact stdio launch command for `packages/mcp` is NOT FOUND in the README (the package exists; its entry point was not read within budget). UNVERIFIED: generic stdio MCP wiring once the package's launch command is confirmed from `packages/mcp`.
  - Hermes (for reference): CLAIMED copy/link `hermes-plugin/` into the Hermes plugins folder as `sous-chef`, then `hermes plugins enable sous-chef`.
- Score: relevance 2 (real timeline/captions/VO/export editing, but aimed at screen recordings, not animation generation), free/local 3 ("Everything runs on your computer"; manual editor needs no keys), maturity 1 (53 stars, v1) = **6**.

### Rank 6 — anomalyco/hex (video — voice)

- URL: https://github.com/anomalyco/hex
- What it does (1 line): Local voice dictation for Mac/Windows/Linux — hold a key, speak, it transcribes on-device and pastes; also records meetings with transcripts (VERIFIED, README). Note: this is speech-to-text, not text-to-speech.
- Ships: Desktop app + CLI (`hex`, `hex transcribe`, `hex mcp`), built-in stdio MCP server for recorded meetings (VERIFIED, README), and two SKILL.md folders (`skills/hex-annotate`, `skills/hex-personal-commands` — tree VERIFIED). No Claude plugin marketplace — NOT FOUND.
- Paid APIs: None found. Quoted: "the first run downloads a speech model; after that nothing leaves your machine" and of the MCP server: "It runs against Hex's local data without launching the app, needs no API key, and sends no audio or text anywhere."
- Stars / last commit: 9,814 stars; last commit 2026-12-07 (VERIFIED via `gh api`).
- Already installed here: YES — `hex 3.5.2` on PATH (VERIFIED 2026-12-07). Nothing to install.
- Install, Windows 11, project-local: not applicable (per-user desktop app, already installed). For a fresh machine: CLAIMED Windows x64 Installer from the README Downloads table (`https://anoma.ly/hex/download/windows-x64-setup`); README states "Linux and Windows installs put `hex` on your PATH". No Windows winget command in README — NOT FOUND (only Homebrew cask for macOS and a Linux curl script).
- Harness wiring:
  - Claude: UNVERIFIED adaptation of the README's generic MCP snippet into project `.mcp.json`: `"hex": { "command": "hex", "args": ["mcp"] }` (snippet itself CLAIMED from README).
  - OpenCode: UNVERIFIED adaptation of the same snippet into project `opencode.json`.
  - agy: NOT FOUND in README. UNVERIFIED: same generic stdio MCP entry; optionally copy the two repo skill folders into `.agents/skills/` (folders tree-VERIFIED, agy loading UNVERIFIED).
- Score: relevance 1 (dictation/transcripts help scripts, VO pickup and subtitle drafting; it does not synthesize voices or animate), free/local 3 (on-device, "needs no API key"), maturity 2 (9,814 stars, commit today) = **6**.

### Rank 7 — kunchenguid/lavish-axi (design)

- URL: https://github.com/kunchenguid/lavish-axi
- What it does (1 line): Local browser editor for agent-generated HTML artifacts — pinpoint elements/text, edit Mermaid diagrams as whiteboards, send feedback to the agent (VERIFIED, README).
- Ships: Agent skill (`lavish`), CLI (`npx -y lavish-axi` / `npm install -g lavish-axi`), Agent Plugin (package root `plugin.json` + `skills/`), optional SessionStart hooks (VERIFIED, README). Explicitly no MCP: "Lavish declares no MCP server - the CLI itself is the agent interface" (VERIFIED quote).
- Paid APIs: None for the core loop. Quoted: "Local-first - Review local HTML artifacts with a local CLI and no cloud dependency in the core feedback loop; hosted sharing through third-party ht-ml.app is explicit and opt-in." README also notes default-on anonymous telemetry (Umami) — a privacy note, not a paywall.
- Stars / last commit: 4,718 stars; last commit 2026-11-29 (VERIFIED via `gh api`).
- Already installed here: YES — globally installed `lavish-axi@0.1.98` (`npm ls -g` and `--version`, VERIFIED 2026-12-07); note this is older than the repo's 0.1.100 release commit (VERIFIED via `gh api`). Project skill folders do not exist yet.
- Install, Windows 11, project-local:
  - CLAIMED: `npx skills add kunchenguid/lavish-axi --skill lavish` — "That is the entire setup - no npm install needed"; by default "the skill lands in the current project's skills directory (`.claude/skills/`, for example)".
  - CLAIMED: zero-setup CLI use via `npx -y lavish-axi` with nothing installed.
  - CLAIMED: global alternative `npm install -g lavish-axi` (already satisfied here at 0.1.98), refreshed with `lavish-axi update`.
- Harness wiring:
  - Claude: CLAIMED `npx skills add kunchenguid/lavish-axi --skill lavish` from the project root (lands in `.claude/skills/` per README example); CLAIMED `lavish-axi setup hooks` installs the SessionStart hook for Claude Code, Codex, OpenCode and GitHub Copilot CLI (README CLI reference).
  - OpenCode: CLAIMED hook support via `lavish-axi setup hooks` (README lists OpenCode). UNVERIFIED: exact project skill target (`.opencode/skills/`) from the `npx skills add` route.
  - agy: NOT FOUND (no agy/Antigravity route in README). UNVERIFIED: zero-setup `npx -y lavish-axi` from any shell — README: "any capable agent can run the CLI directly with nothing installed at all" (CLAIMED).
- Score: relevance 1 (useful for reviewing storyboards/shot lists/HTML frames, not a video renderer), free/local 3 (local-first core loop), maturity 2 (4,718 stars, commit 2026-11-29) = **6**.

### Rank 8 — Donchitos/Claude-Code-Game-Studios (game)

- URL: https://github.com/Donchitos/Claude-Code-Game-Studios
- What it does (1 line): Template that turns Claude Code into a game dev studio — describe a game, it writes a brief and builds a playable browser game, with 49 agents and 75 workflow skills (VERIFIED, README).
- Ships: Claude-native skill/agent template: `.claude/skills/` (75 skills, subdirectory each — CLAIMED in README structure section), `.claude/agents/` (49 agent files — tree VERIFIED), hooks and `project.yaml`. No MCP server, no OpenCode/agy build — NOT FOUND.
- Paid APIs: Template itself free; harness is the cost. Quoted: "Claude Code Game Studios is free and open source." Prerequisites include "Claude Code — the native installer is recommended (`npm install -g @anthropic-ai/claude-code` also works, on Node.js 22+)" (CLAIMED, README) — Claude Code runs on a paid subscription in this setup.
- Stars / last commit: 42,372 stars; last commit 2026-11-09 (VERIFIED via `gh api`).
- Already installed here: Claude Code present (`where claude` VERIFIED); the template is not in this project (no `.claude/` folder, VERIFIED). Git for Windows/git present (VERIFIED `where git`); README wants Git Bash on Windows for hooks (CLAIMED).
- Install, Windows 11, project-local:
  - CLAIMED: `git clone https://github.com/Donchitos/Claude-Code-Game-Studios.git my-game`, then open Claude Code in that root (the folder holding `CLAUDE.md` and `project.yaml`) and run `claude`; start with `/prototype` or `/start`.
  - UNVERIFIED: cloning to a subfolder of this project (e.g. `tools\game-studios\`) instead of a standalone game root — README prescribes using the clone as the project root, so treat this as a nested template to copy from, not a drop-in skill pack.
- Harness wiring:
  - Claude: CLAIMED clone-as-project-root route above; README platform note: "Primary development on Windows 10 with Git Bash" (VERIFIED quote) — closest fit, Windows-supported.
  - OpenCode: NOT FOUND — no OpenCode route in README. UNVERIFIED: copying skill folders from `.claude/skills/` into project `.opencode/skills/`; expect the Claude hooks/agents/permissions machinery not to transfer.
  - agy: NOT FOUND — no agy route in README. UNVERIFIED: same copy into project `.agents/skills/`, with the same caveat.
- Score: relevance 0 for the folklore video remake (it is the top pick here for later small games), free/local 2 (template free/local; Claude Code harness paid), maturity 3 (42,372 stars, commit 2026-11-09) = **5**.

## Repos rejected (32 of 40)

- HKUDS/DeepTutor — tutoring app; not video/game/design.
- trycua/cua — computer-use agent infrastructure and benchmarks; not a creation tool.
- fundamental-research-labs/mog — programmable spreadsheet platform; office/data, out of scope.
- herdrdev/herdr — coding-agent terminal runtime; agent infrastructure.
- winboat-org/winboat — run Windows apps on Linux; OS compatibility layer.
- xlwings/xlwings — Python↔Excel bridge; office automation, not visual/video/game design.
- kunchenguid/firstmate — multi-agent crew coordination; workflow tooling.
- kunchenguid/backpass — trains AGENTS.md files; agent-configuration tooling.
- phone-harness/phone-harness — agent control of a phone; device control, not creation.
- lidge-jun/opencodex — LLM provider proxy for coding CLIs; routing infrastructure.
- router-for-me/CLIProxyAPI — wraps coding subscriptions as an API; routing infrastructure.
- Gaurav-Gosain/tuios — terminal window manager for agents; workspace tooling.
- fundamental-research-labs/streetbench — finance forecasting benchmark; evaluation dataset, not a tool for this project.
- ZingerLittleBee/Heeler — phone/tablet console for coding agents; remote-control UI for agents.
- NationalSecurityAgency/ghidra — binary reverse-engineering framework; not video/game/design authoring.
- morluto/rea — reverse-engineering tool ("RE anything"); same, out of categories.
- amanthanvi/noctty — Windows terminal emulator; shell replacement.
- vercel-labs/agent-desktop — computer-use CLI for agents; desktop control, not media creation.
- thu-vu92/claude-code-data-analysis — data-analysis video companion code; analytics workflow.
- sdv-dev/SDV — synthetic tabular data generation; data tooling.
- anomalyco/browse — real-browser MCP for agents; research/browse infrastructure (used by the teardown lane, but not a video/game/design creation tool).
- D4Vinci/Scrapling — web-scraping framework; data extraction.
- imputnet/helium — web browser; consumption tool.
- VictorTaelin/OptMem — agent memory prompt/script; agent infrastructure.
- sandbox-quantum/switch — AI teammates in chat platforms; messaging infrastructure.
- kunchenguid/quota-axi — LLM quota visibility for agents; meta tooling.
- kunchenguid/axi — agent-CLI design principles; meta/design-of-agents, not visual/UI design for this project.
- js13kGames/games — production code of finished js13kGames entries; deep-checked and dropped: no README (404 via `gh api`, VERIFIED), and no installable tool/skill/MCP/CLI surface found in the tree (top level: `config.js`, `package.json`, `games/`, `index.ts`) — example code only.
- tangency-labs/solidcraft — parametric 3D CAD (Rust, MCP automation); engineering modelling adjacent to design, but no animation/video/UI authoring for this project's needs — dropped as off-target (revisit only for 3D props/CAD).
- eliasstravik/shepherdr — Herdr plugin to run agents from phone/desktop; agent infrastructure.
- travisjeffery/herdr-quartermaster — Herdr coordination plugin (worktrees/beads); agent infrastructure.
- MattJColes/herdr-web-browser — browser pane inside Herdr for agents; preview tooling, not creation.

## Gaps

- NOT FOUND on this list: any dedicated free/local TTS (voiceover synthesis), AI image/video generation, or animation-rigging tool. Hex is speech-to-text dictation, not TTS. HyperFrames' `/media-use` skill can call "HeyGen or free local tools" (VERIFIED quote) but the list itself contains no local image-gen/TTS repo — the folklore pipeline's image/animation/voice generation step has no candidate here.
- NOT FOUND: Remotion itself is not on the list (HyperFrames, rank 1, ships a `/remotion-to-hyperframes` port skill — VERIFIED, README).
- DaVinci free-edition path is thin on Windows: README Windows bridge paths "shipped unverified" (VERIFIED quote) before later user reports, and "treat the bridge as a 21.0.x path" — a Windows free-edition setup remains a risk even if Resolve is installed.
- Sous-Chef's MCP stdio launch command is NOT FOUND in its README (package `packages/mcp` exists — VERIFIED), so Claude/OpenCode/agy wiring cannot be written faithfully yet; inspect `packages/mcp` before attempting.
- agy (Antigravity) wiring is NOT FOUND in nearly every kept README — tested clients are typically Claude Code and Codex. Every agy step above is therefore UNVERIFIED and needs a load-check in agy itself.
- Game Studios is Claude-native (hooks, agents, permissions in `.claude/` — VERIFIED tree); OpenCode/agy portability is NOT FOUND and likely partial at best.
- `npx skills add` per-harness landing directories (`.claude/skills/` vs `.opencode/skills/` vs `.agents/skills/`) are README-claimed only for the generic case; exact targets per harness were not run (installing was out of scope).
- Python version friction: local default Python is 3.14.2 (VERIFIED), while DaVinci prefers 3.10–3.12 (CLAIMED) and Sous-Chef's WhisperX sidecar wants Python 3.11 (CLAIMED) — neither older interpreter was confirmed present.
