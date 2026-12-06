"""Write every problem's figures into its assets/ folder.

Usage (from the repo root):
    python viz/build.py            # all problems
    python viz/build.py 0001 0206  # only folders containing these strings

Each figure is written twice: <name>-light.svg and <name>-dark.svg.
"""

import sys
from functools import partial
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import figures, figs_arrays, figs_dp, figs_lists_trees, figs_misc  # noqa: E401,F401,E402  (they register problems)
from index import write_root  # noqa: E402
from registry import FIGURES, ROOT, read_meta  # noqa: E402
from svg import THEMES, banner  # noqa: E402


def all_figures(folder: str) -> dict:
    meta = read_meta(folder)
    entry = FIGURES.get(folder) or {"time": meta["time"] or "?", "space": meta["space"] or "?",
                                    "pattern": meta["pattern"] or "add a pattern", "figs": {}}
    tags = [t.split(" (")[0] for t in meta["tags"]]
    figs = {"banner": partial(banner, num=meta["num"], title=meta["title"], difficulty=meta["difficulty"],
                              tags=tags, time=entry["time"], space=entry["space"], pattern=entry["pattern"])}
    figs.update(entry["figs"])
    return figs


def main(filters):
    count = 0
    folders = sorted(p.parent.relative_to(ROOT).as_posix() for p in ROOT.glob("*/[0-9]*/README.md"))
    for folder in folders:
        if filters and not any(f in folder for f in filters):
            continue
        out = ROOT / folder / "assets"
        out.mkdir(exist_ok=True)
        for name, draw in all_figures(folder).items():
            for t in THEMES:
                (out / f"{name}-{t.name}.svg").write_text(draw(t), encoding="utf-8")
                count += 1
    print(f"Wrote {count} SVG files.")
    if not filters:
        print(f"Updated the README index and overview ({write_root(THEMES)} problems).")


if __name__ == "__main__":
    main(sys.argv[1:])
