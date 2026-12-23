"""Render film F previs shots: python render.py c11 c12 ...  -> out/<shot>.mp4 and a timed strip."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "e-ink/previs"))
import render  # noqa: E402
from concurrent.futures import ThreadPoolExecutor  # noqa: E402
with ThreadPoolExecutor(3) as x:  # one browser per shot, three at a time
    list(x.map(lambda s: render.main(s, HERE), sys.argv[1:]))
