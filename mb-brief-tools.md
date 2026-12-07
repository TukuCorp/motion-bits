# Brief tools: shortlist video/game/design tools from one GitHub star list

Folder: this folder. Output file: `mb-tools.md`. Throwaway files go in `_mb/`. Today is 2026-12-07.
Context: the user is setting up this project (motion-bits) to make short AI-assisted animated videos (first job: remake a folklore-style animated video, free/local tools only), and later small games and visual designs. Agents used here: Claude Code, agy (Antigravity CLI) and OpenCode. Another lane (`skills`) covers the star list "skills-plugins"; another (`teardown`) analyses the source video. Stay on the list below.
Out of scope: installing anything; editing files other than your output; the other lanes' files (`mb-skills.md`, `teardown/`, `source/`).

## Task
1. Read every repo in https://github.com/stars/tukumalu/lists/tool (follow `?page=2`, `?page=3` ... until empty). Record all repos to `_mb/tools-all.tsv` (owner/repo, one-line description).
2. Keep only repos relevant to: video creation/editing (ffmpeg, Remotion, motion graphics, animation, AI video/image gen, TTS/voice, music, subtitles), game making, or visual/UI design. Target 5-15 kept.
3. For each kept repo, open its README and record: name, URL, what it does (1 line), category (video / game / design), what it ships (Claude skill folder SKILL.md, plugin, MCP server, CLI), whether it needs paid APIs (free/local vs paid key, quote the README sentence), stars count, last commit date.
4. For each kept repo give install steps on Windows 11, project-local where the tool allows (venv in `.venv/`, `npx`/local `node_modules`, portable binary in `tools/`), else the global command (winget/pip/npm). Note whether it ships an agent integration (Claude skill, MCP server, OpenCode/agy config) and the project-local wiring for each harness: Claude `.mcp.json` / `.claude/skills/`, OpenCode `opencode.json` / `.opencode/skills/`, agy `.agents/skills/`. Check whether it is already installed (`where <cmd>`, `pip show`, `npm ls -g`) and say so. Label each step CLAIMED (README) or UNVERIFIED (your guess).
5. Rank kept repos by usefulness for "remake an animated folklore short with free/local tools": score 0-3 each on relevance, free/local, maturity (stars+recency). Max 9.

## Evidence rules
- Source = the repo README / files on GitHub. Label claims VERIFIED (seen in repo files, with URL), CLAIMED, NOT FOUND. NOT FOUND is acceptable. Never invent repo names or commands.

## Hard rules
1. No raw HTML/JSON dumps in terminal or files; extract with scripts.
2. UTF-8; avoid the dollar sign in shell text. Use `webfetch`/`websearch` or `gh api` (gh is logged in: `gh api users/tukumalu/starred` does not cover lists, so use the list web pages).
3. Budget ~40 fetches total. At the budget, write what you have.

## Output
`mb-tools.md`: Method; Ranked table (rank, repo, URL, category, ships, free/local, score); Per-repo install block (Claude / OpenCode / agy commands); Repos rejected (one line each, reason); Gaps.

## Done when
Every list page was read (state count); every kept row has all fields or NOT FOUND; every install command has a label. Re-read the file before the last action.

## Last action (mandatory)
hc send t17j "tools finished: N kept of M, file mb-tools.md"
(real numbers). If incomplete, still send it with "partial".
