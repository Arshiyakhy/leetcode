"""Root README: the overview graphic and the problem index tables."""

import re
from pathlib import Path

from registry import FIGURES, ROOT, read_meta
from svg import Canvas, Theme, text_w

TOPICS = [
    ("arrays", "Arrays & hashing"), ("two-pointers", "Two pointers"), ("sliding-window", "Sliding window"),
    ("stacks-queues", "Stack"), ("binary-search", "Binary search"), ("linked-list", "Linked list"),
    ("trees", "Trees"), ("heaps", "Heap / priority queue"), ("backtracking", "Backtracking"),
    ("graphs", "Graphs"), ("dp", "Dynamic programming"), ("greedy", "Greedy, intervals & math"),
]
DOT = {"Easy": "🟢", "Medium": "🟡", "Hard": "🔴"}
START, END = "<!-- index:start -->", "<!-- index:end -->"


def problems():
    out = []
    for p in sorted(ROOT.glob("*/[0-9]*/README.md")):
        folder = p.parent.relative_to(ROOT).as_posix()
        meta = read_meta(folder)
        meta.update(folder=folder, topic=folder.split("/")[0],
                    **{k: FIGURES.get(folder, {}).get(k) or meta.get(k, "") for k in ("time", "space", "pattern")})
        out.append(meta)
    return out


def overview(t: Theme, probs) -> str:
    W, H = 960, 250
    c = Canvas(W, H, t)
    n = len(probs)
    c.out.append(f'<path d="M0.75,14.75 a14,14 0 0 1 14,-14 H230 V{H - 0.75} H14.75 a14,14 0 0 1 -14,-14 Z" fill="{t.acc}"/>')
    c.text(115, 128, str(n), size=96, fill="on_acc", weight=800, anchor="middle")
    c.text(115, 166, "problems solved", size=17, fill="on_acc", weight=600, anchor="middle")
    x0 = 266
    c.text(x0, 46, "By difficulty", size=15, fill="mute", weight=600)
    bx, bw = x0, W - x0 - 40
    diffs = [(d, sum(p["difficulty"] == d for p in probs)) for d in ("Easy", "Medium", "Hard")]
    cols = {"Easy": "green", "Medium": "#bf8700" if t.name == "light" else "#d29922", "Hard": "#cf222e" if t.name == "light" else "#f85149"}
    px = bx
    for d, k in diffs:
        if not k:
            continue
        w = bw * k / n
        c.rect(px, 58, w - 3, 26, fill=cols[d], r=6)
        label = f"{d} {k}"
        if text_w(label, 14, bold=True) < w - 16:
            c.text(px + 10, 76, label, size=14, fill="on_acc", weight=700)
        px += w
    c.text(x0, 120, "By topic", size=15, fill="mute", weight=600)
    present = [(name, sum(p["topic"] == key for p in probs)) for key, name in TOPICS]
    present = [(nm, k) for nm, k in present if k]
    colw = (W - x0 - 40) / 2
    per = (len(present) + 1) // 2
    mx = max(k for _, k in present)
    for i, (nm, k) in enumerate(present):
        cx = x0 + (i // per) * colw
        cy = 140 + (i % per) * 19
        c.text(cx, cy + 12, nm, size=13, fill="ink")
        c.rect(cx + 170, cy + 2, (colw - 220) * k / mx, 12, fill="blue", r=3)
        c.text(cx + 176 + (colw - 220) * k / mx, cy + 12, str(k), size=12, fill="mute", weight=700, mono=True)
    return c.svg(f"{n} problems solved")


def index_markdown(probs) -> str:
    rows = ['<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="assets/overview-dark.svg">\n'
            '  <img alt="Overview of solved problems by difficulty and topic" src="assets/overview-light.svg" width="100%">\n</picture>\n']
    for key, name in TOPICS:
        group = sorted((p for p in probs if p["topic"] == key), key=lambda p: p["num"])
        if not group:
            continue
        rows.append(f"### {name}\n")
        rows.append("| # | Problem | Difficulty | Pattern | Time | Space |\n| --: | :-- | :-- | :-- | :-: | :-: |")
        for p in group:
            rows.append(f"| {p['num']} | [{p['title']}]({p['folder']}) | {DOT.get(p['difficulty'], '')}&nbsp;{p['difficulty']} | "
                        f"{p['pattern']} | {p['time']} | {p['space']} |")
        rows.append("")
    return "\n".join(rows)


def write_root(themes):
    probs = problems()
    (ROOT / "assets").mkdir(exist_ok=True)
    for t in themes:
        (ROOT / "assets" / f"overview-{t.name}.svg").write_text(overview(t, probs), encoding="utf-8")
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    block = f"{START}\n{index_markdown(probs)}\n{END}"
    if START in text:
        text = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    else:
        text = re.sub(r"## Index\n.*?(?=\n## )", lambda _: f"## Index\n\n{block}\n", text, flags=re.S)
    readme.write_text(text, encoding="utf-8")
    return len(probs)
