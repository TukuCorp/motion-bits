"""House rules a machine can check. Each failure names the fix."""
import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def tracked(pattern):
    out = subprocess.run(["git", "-c", "core.quotepath=off", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", pattern], cwd=ROOT, capture_output=True, check=True)
    return [ROOT / n for n in out.stdout.decode("utf-8").split("\0") if n and (ROOT / n).exists()]


def film_code_used_by(source, film_modules):
    """What a shared script takes from a film folder: a productions path on sys.path or naming a .py file, or a module only a film has."""
    tree, found = ast.parse(source), []

    def words(node):
        parts = [n for n in ast.walk(node) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
        return "/".join(n.value.replace("\\", "/") for n in sorted(parts, key=lambda n: (n.lineno, n.col_offset)))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found += [a.name for a in node.names if a.name.split(".")[0] in film_modules]
        elif isinstance(node, ast.ImportFrom) and (node.module or "").split(".")[0] in film_modules:
            found.append(node.module)
        elif isinstance(node, ast.Call) and ast.unparse(node.func).split(".")[-1] in ("import_module", "__import__") and words(node).split(".")[0] in film_modules:
            found.append(ast.unparse(node))
        elif isinstance(node, (ast.Assign, ast.AugAssign, ast.Call)) and "sys.path" in ast.unparse(node) and "productions" in words(node):
            found.append(ast.unparse(node))
        elif isinstance(node, (ast.BinOp, ast.Call, ast.Constant)) and re.search(r"productions/[^* ]*\.py$", words(node)):
            found.append(ast.unparse(node))
    return found


def test_scripts_never_use_code_from_a_film_folder():
    shared = {p.stem for p in (ROOT / "scripts").glob("*.py")}
    films = {p.stem for p in tracked("productions/**/*.py")} - shared - set(sys.stdlib_module_names)
    bad = {p.name: use for p in (ROOT / "scripts").glob("*.py") if (use := film_code_used_by(p.read_text(encoding="utf-8"), films))}
    assert not bad, f"scripts/ must not depend on one film; move the shared code into scripts/: {bad}"


def test_the_rule_catches_each_way_of_borrowing():
    for line in ('sys.path[:0] = [str(ROOT / "productions/x/src")]', 'sys.path.insert(0, "productions/x")', "import paint", "from paint import run", 'TOOL = ROOT / "productions" / "x/omni.py"', 'TOOL = "productions/x/omni.py"',
                 'os.path.join(ROOT, "productions", "x", "omni.py")', 'ROOT.joinpath("productions", "omni.py")', 'importlib.import_module("paint")'):
        assert film_code_used_by(line, {"paint"}), line
    for line in ('import json\nOUT = ROOT / "productions/x/film.mp4"', '"""Never put productions/ on sys.path."""', 'FILMS = ROOT.glob("productions/**/*.py")'):
        assert not film_code_used_by(line, {"paint"}), line
