"""Root README: the overview graphic and the problem index tables."""

import re
from pathlib import Path

from lists import BLIND_75, NEETCODE_150, NEETCODE_SLUGS, lists_for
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
        slug = folder.split("/")[1].split("-", 1)[1]
        meta.update(folder=folder, topic=folder.split("/")[0], slug=slug, lists=lists_for(slug),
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


def neetcode_map(t: Theme, probs) -> str:
    """All 150 NeetCode problems as tiles, one row per category; solved tiles are filled."""
    solved = {p["slug"]: p["difficulty"] for p in probs}
    cols = {"Easy": t.green, "Medium": "#bf8700" if t.name == "light" else "#d29922",
            "Hard": "#cf222e" if t.name == "light" else "#f85149"}
    W, tile, gap, row_h, name_w = 1060, 15, 3, 28, 180
    half = (len(NEETCODE_150) + 1) // 2
    H = 96 + half * row_h + 44
    c = Canvas(W, H, t)
    n_nc = sum(s in solved for s in NEETCODE_SLUGS)
    n_b75 = sum(s in solved for s in BLIND_75)
    c.text(28, 42, "NeetCode 150", size=22, weight=800)
    c.text(28 + text_w("NeetCode 150", 22, bold=True) + 14, 42, f"{n_nc} / 150 solved", size=16, fill="mute", weight=600)
    c.text(W - 28, 42, f"Blind 75: {n_b75} / 75", size=16, fill="mute", weight=600, anchor="end")
    c.rect(28, 56, W - 56, 8, fill="cell", r=4)
    c.rect(28, 56, (W - 56) * n_nc / 150, 8, fill="acc", r=4)
    for i, (cat, items) in enumerate(NEETCODE_150):
        x = 28 + (i // half) * ((W - 56) / 2 + 12)
        y = 96 + (i % half) * row_h
        done = sum(slug in solved for _, slug, _, _ in items)
        c.text(x, y + 13, cat, size=13, fill="ink" if done else "mute", weight=600 if done else 400)
        for k, (_, slug, _, diff) in enumerate(items):
            tx = x + name_w + k * (tile + gap)
            if slug in solved:
                c.rect(tx, y, tile, tile, fill=cols[diff], r=4)
            else:
                c.rect(tx, y, tile, tile, fill="cell", stroke="line", r=4, sw=1)
        c.text(x + name_w + 15 * (tile + gap) + 6, y + 13, f"{done}/{len(items)}", size=12, fill="mute", weight=700, mono=True)
    ly = H - 22
    lx = 28
    for label, col in (("Easy", cols["Easy"]), ("Medium", cols["Medium"]), ("Hard", cols["Hard"])):
        c.rect(lx, ly - 11, 12, 12, fill=col, r=3)
        c.text(lx + 18, ly, label, size=12, fill="mute")
        lx += 18 + text_w(label, 12) + 18
    c.rect(lx, ly - 11, 12, 12, fill="cell", stroke="line", r=3, sw=1)
    c.text(lx + 18, ly, "not solved yet", size=12, fill="mute")
    return c.svg(f"NeetCode 150 progress: {n_nc} of 150 solved")


def _picture(name: str, alt: str) -> str:
    return (f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">\n'
            f'  <img alt="{alt}" src="assets/{name}-light.svg" width="100%">\n</picture>\n')


def _tables(probs, heading="###") -> list[str]:
    rows = []
    for key, name in TOPICS:
        group = sorted((p for p in probs if p["topic"] == key), key=lambda p: p["num"])
        if not group:
            continue
        rows.append(f"{heading} {name}\n")
        rows.append("| # | Problem | Difficulty | Pattern | Time | Space |\n| --: | :-- | :-- | :-- | :-: | :-: |")
        for p in group:
            star = " ⭐" if "Blind 75" in p["lists"] else ""
            rows.append(f"| {p['num']} | [{p['title']}]({p['folder']}){star} | {DOT.get(p['difficulty'], '')}&nbsp;{p['difficulty']} | "
                        f"{p['pattern']} | {p['time']} | {p['space']} |")
        rows.append("")
    return rows


def index_markdown(probs) -> str:
    nc = [p for p in probs if "NeetCode 150" in p["lists"]]
    beyond = [p for p in probs if "NeetCode 150" not in p["lists"]]
    n_b75 = sum("Blind 75" in p["lists"] for p in probs)
    rows = [_picture("overview", "Overview of solved problems by difficulty and topic")]
    rows.append("> **Study it interactively:** the [review notebook](https://arshiyakhy.github.io/leetcode/) has a progress dashboard, search and filters, "
                "a live Python runner and spaced-repetition flashcards. Build it locally with `python review/build.py`.\n")
    rows.append("## Part 1 · NeetCode 150\n")
    rows.append(f"**{len(nc)} / 150** solved · **{n_b75} / 75** of the Blind 75 (marked ⭐)\n")
    rows.append(_picture("neetcode", "NeetCode 150 progress map, one tile per problem"))
    rows += _tables(nc)
    rows.append("## Part 2 · Beyond the 150\n")
    rows.append(f"**{len(beyond)}** more problems solved outside the NeetCode 150.\n")
    rows += _tables(beyond)
    return "\n".join(rows)


def write_root(themes):
    probs = problems()
    (ROOT / "assets").mkdir(exist_ok=True)
    for t in themes:
        (ROOT / "assets" / f"overview-{t.name}.svg").write_text(overview(t, probs), encoding="utf-8")
        (ROOT / "assets" / f"neetcode-{t.name}.svg").write_text(neetcode_map(t, probs), encoding="utf-8")
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    block = f"{START}\n{index_markdown(probs)}\n{END}"
    if START in text:
        text = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    else:
        text = re.sub(r"## Index\n.*?(?=\n## )", lambda _: f"## Index\n\n{block}\n", text, flags=re.S)
    readme.write_text(text, encoding="utf-8")
    return len(probs)
