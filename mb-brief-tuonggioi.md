# Brief tuonggioi: plot and visual bible for "Tưởng Giới" (Nhất Quang, 2022)

Folder: this folder. Output file: `productions/tuong-gioi/research.md`. Throwaway files go in `_mb/`. Today is 2026-12-07.
Context: the user (who has the author's permission) will adapt the Vietnamese fantasy novel *Tưởng Giới* by Nhất Quang (NXB Hội Nhà Văn / Sbooks, 2022, 20 chapters) into a ~60 s pop-up papercraft animated short, built in three.js with the papercraft skill, in the style of `teardown/shots.md` (11 set pieces in story order, no narration, music only). This lane only researches; it builds nothing.
Out of scope: writing code; editing any file other than your output; inventing plot events no source states.

## Task
1. Read these sources first, then search for more Vietnamese reviews, interviews with Nhất Quang, Sbooks posts and the book blurb:
   - https://minivangettingaround.substack.com/p/review-truyen-tuong-gioi-p1-yeu-to
   - https://spiderum.com/bai-dang/TUONG-GIOI-NHAT-QUANG-TIN-LUC-CUA-BAN-DEN-TU-DAU-8IODYtmd56Kn
   - https://tramdoc.net/tuong-gioi-hanh-trinh-kham-pha-thien-menh-cuoc-doi/
   - https://thuvienvatly.com/review/tuong-gioi
   - https://www.vinabook.com/products/tuong-gioi and https://www.fahasa.com/tuong-gioi-dua-con-tro-ve.html (note: "Đứa Con Trở Về" may be a separate volume; say what it is)
2. Plot: the story in order, as fully as the sources allow: inciting event, journey stages, places, conflicts, climax, ending. One row per event: event, chapter if known, source URL, label.
3. Characters: name, role, what they look like (clothes, colours, creatures, props) with source quotes; folklore origin (Kim Quy, Cuội, Chị Hằng, Làng Đa, ...).
4. Places: name, description, mood and colours with source quotes. These become the paper dioramas.
5. Propose 10-12 set pieces for a 60 s film in story order. Each: title (Vietnamese + English), place, characters, the single visual action, a suggested camera move (push-in / fly-through past foreground layers / top-down / pull-back), a palette of 3-5 colours, duration (2.5-8 s, total about 60 s). The last shot ends on a title sign "TƯỞNG GIỚI". Mark each set piece as SOURCED (event in sources) or BRIDGE (your invented visual link; keep these few).
6. Visual motifs: Vietnamese patterns for printed card textures (Đông Hồ woodblock prints, bronze drum Đông Sơn motifs, lotus, bamboo, turtle shell), with which places they suit.

## Evidence rules
Label every claim VERIFIED (the source states it; URL), CLAIMED (publisher's marketing), UNVERIFIED (your inference). NOT FOUND is acceptable. Quote Vietnamese exactly; check by script that each quote appears on the fetched page, and drop quotes that don't.

## Hard rules
1. No raw HTML dumps; extract by script.
2. Write in Vietnamese with English headers; UTF-8; avoid the dollar sign in shell text.
3. About 25 fetches. At the budget, write what you have and list gaps.

## Output
`productions/tuong-gioi/research.md`: Sources table; Plot timeline; Characters; Places; Set-piece list (table); Motifs; Gaps (what only the book itself can answer).

## Done when
Every plot row and character trait has a label and a URL or NOT FOUND; the set-piece durations sum to 55-65 s; there are at most 3 BRIDGE set pieces. Re-read before the last action.

## Last action (mandatory)
hc send t17j "tuonggioi finished: N set pieces, file productions/tuong-gioi/research.md"
