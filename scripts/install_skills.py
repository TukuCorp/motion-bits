"""Copy the approved skills from _mb/src clones into each harness's project skill folder.

Re-runnable: replaces each skill folder. Usage: python -X utf8 scripts/install_skills.py [name ...]
With names, installs only those (the other clones need not exist).
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_mb" / "src"
RENAME = {"alchaincyf_huashu-art-motion": "huashu-art-motion", "JDhruv14_line-art-animation": "line-art-animation"}
# Demo videos and VCS data are not needed by the skills and would bloat three tracked copies.
IGNORE = shutil.ignore_patterns(".git", "node_modules", "showcase", "media")
TARGETS = [ROOT / ".claude" / "skills", ROOT / ".opencode" / "skills", ROOT / ".agents" / "skills"]


def skill_dirs():
    yield SRC / "xikhar_papercraft/skills/papercraft"
    yield SRC / "xikhar_pixelcore/skills/pixelcore"
    for name in ["hyperframes", "hyperframes-cli", "reverse-any-video", "style-sampling", "media-use"]:
        yield SRC / "heygen-com_hyperframes/skills" / name
    yield SRC / "pbakaus_impeccable/.agents/skills/impeccable"
    emil = SRC / "emilkowalski_skills/skills"
    yield from sorted(emil.iterdir()) if emil.is_dir() else [emil]
    # Added 2026-12-09 from the mbtools hunt (mbtools-shortlist.md). Repo-root skills are renamed via RENAME.
    yield SRC / "alchaincyf_huashu-art-motion"
    yield SRC / "alexgreensh_anidoodle/skills/anidoodle"
    yield SRC / "JDhruv14_line-art-animation"
    # Game template (Donchitos/Claude-Code-Game-Studios) lives whole in games/studio: its skills need
    # its own .claude/scripts and hooks, and its `prototype` skill clashes with emilkowalski's.


def main():
    only = set(sys.argv[1:])
    seen = {}
    for d in skill_dirs():
        if only and RENAME.get(d.name, d.name) not in only:
            continue
        if not (d / "SKILL.md").is_file():
            sys.exit(f"missing SKILL.md: {d}")
        name = RENAME.get(d.name, d.name)
        if name in seen:
            sys.exit(f"name clash: {name} from {seen[name]} and {d}")
        seen[name] = d
    for t in TARGETS:
        t.mkdir(parents=True, exist_ok=True)
        for name, d in seen.items():
            dest = t / name
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(d, dest, ignore=IGNORE)
    print(f"installed {len(seen)} skills x {len(TARGETS)} harnesses")


if __name__ == "__main__":
    main()
