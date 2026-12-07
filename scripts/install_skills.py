"""Copy the approved skills from _mb/src clones into each harness's project skill folder.

Re-runnable: replaces each skill folder. Usage: python -X utf8 scripts/install_skills.py
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_mb" / "src"
TARGETS = [ROOT / ".claude" / "skills", ROOT / ".opencode" / "skills", ROOT / ".agents" / "skills"]


def skill_dirs():
    yield SRC / "xikhar_papercraft/skills/papercraft"
    yield SRC / "xikhar_pixelcore/skills/pixelcore"
    for name in ["hyperframes", "hyperframes-cli", "reverse-any-video", "style-sampling", "media-use"]:
        yield SRC / "heygen-com_hyperframes/skills" / name
    yield SRC / "pbakaus_impeccable/.agents/skills/impeccable"
    yield from sorted((SRC / "emilkowalski_skills/skills").iterdir())
    # Game template (Donchitos/Claude-Code-Game-Studios) lives whole in games/studio: its skills need
    # its own .claude/scripts and hooks, and its `prototype` skill clashes with emilkowalski's.


def main():
    seen = {}
    for d in skill_dirs():
        if not (d / "SKILL.md").is_file():
            sys.exit(f"missing SKILL.md: {d}")
        if d.name in seen:
            sys.exit(f"name clash: {d.name} from {seen[d.name]} and {d}")
        seen[d.name] = d
    for t in TARGETS:
        t.mkdir(parents=True, exist_ok=True)
        for name, d in seen.items():
            dest = t / name
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(d, dest)
    print(f"installed {len(seen)} skills x {len(TARGETS)} harnesses")


if __name__ == "__main__":
    main()
