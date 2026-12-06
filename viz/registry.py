"""Problem registry and README metadata reader."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIGURES: dict[str, dict] = {}


def problem(folder, time, space, pattern, tip, caption=""):
    """Register a problem.

    time / space / pattern go on the banner, tip is the one-line idea for the
    README, caption is shown under the walkthrough figure. The decorated
    function returns {figure_name: draw(theme) -> svg}.
    """
    def deco(fn):
        FIGURES[folder] = {"time": time, "space": space, "pattern": pattern, "tip": tip,
                           "caption": caption, "figs": fn()}
        return fn
    return deco


def read_meta(folder: str) -> dict:
    """Number, title, difficulty, tags and link, from either README format:
    the original '# 1. Two Sum' + '**Difficulty:** Easy' header, or the
    hidden '<!-- ... -->' block at the top of a converted README."""
    text = (ROOT / folder / "README.md").read_text(encoding="utf-8")
    name = Path(folder).name
    num = int(name.split("-", 1)[0])

    def field(key):
        m = re.search(rf"^(?:\*\*)?{key}:(?:\*\*)?\s*(.+?)\s*$", text, re.M)
        return m.group(1).strip() if m else ""

    title = field("Title")
    if not title:
        m = re.search(r"^#\s+\d+\.\s*(.+?)\s*$", text, re.M)
        title = m.group(1) if m else name.split("-", 1)[1].replace("-", " ").title()
    return {
        "num": num,
        "title": title,
        "difficulty": field("Difficulty") or "Medium",
        "tags": [t.strip() for t in field("Topic").split(",") if t.strip()],
        "link": field("Link"),
        # optional, for problems without an entry in viz/figs_*.py yet
        "time": field("Time"), "space": field("Space"), "pattern": field("Pattern"),
    }
