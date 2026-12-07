"""Build review/index.html: one readable page with every solved problem.

Usage (from the repo root):
    python review/build.py

Reads every <topic>/<number>-<slug>/ folder (README.md + solution.py, solution.c
and/or solution.cpp) and fills review/template.html with that data, plus the full
NeetCode 150 / Blind 75 lists for the progress dashboard.
"""

import base64
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / "review"
sys.path.insert(0, str(ROOT / "viz"))
import figures, figs_arrays, figs_dp, figs_lists_trees, figs_misc  # noqa: E401,F401,E402  (fill FIGURES)
from lists import BLIND_75, NEETCODE_150, lists_for  # noqa: E402
from registry import FIGURES  # noqa: E402
FOLDER = re.compile(r"^(\d{1,4})-[a-z0-9-]+$")

# Topic order for the sidebar; anything else is appended alphabetically.
TOPIC_ORDER = [
    "arrays", "two-pointers", "sliding-window", "stacks-queues", "binary-search",
    "linked-list", "trees", "heaps", "backtracking", "graphs", "dp", "greedy",
]
TOPIC_NAMES = {"dp": "Dynamic programming", "stacks-queues": "Stacks and queues"}


def topic_name(folder: str) -> str:
    return TOPIC_NAMES.get(folder, folder.replace("-", " ").capitalize())


def meta(text: str, key: str) -> str:
    m = re.search(rf"^(?:\*\*)?{key}:(?:\*\*)?\s*(.+?)\s*$", text, re.M)
    return m.group(1) if m else ""


ALERTS = {"TIP": "Key idea", "IMPORTANT": "Pattern to remember", "WARNING": "Watch out",
          "CAUTION": "Watch out", "NOTE": "Note"}


def inline_figures(body: str, problem_dir: Path) -> str:
    """Swap each <picture> for two embedded images, one per theme."""
    def repl(m):
        light = re.search(r'src="(assets/[^"]+)"', m.group(0))
        if not light:
            return ""
        alt = re.search(r'alt="([^"]*)"', m.group(0))
        alt = alt.group(1) if alt else ""
        out = []
        for cls, rel in (("fig-l", light.group(1)), ("fig-d", light.group(1).replace("-light.", "-dark."))):
            f = problem_dir / rel
            if f.exists():
                data = base64.b64encode(f.read_bytes()).decode()
                out.append(f'<img class="fig {cls}" alt="{alt}" src="data:image/svg+xml;base64,{data}">')
        return "\n".join(out)
    return re.sub(r"<picture>.*?</picture>", repl, body, flags=re.S)


def load(problem_dir: Path) -> dict:
    readme = problem_dir / "README.md"
    solution = problem_dir / "solution.py"
    lang = "python"
    if not solution.exists() and (problem_dir / "solution.c").exists():
        solution, lang = problem_dir / "solution.c", "c"
    langs = [name for ext, name in (("py", "Python"), ("c", "C"), ("cpp", "C++")) if (problem_dir / f"solution.{ext}").exists()]
    text = readme.read_text(encoding="utf-8") if readme.exists() else ""
    num = int(FOLDER.match(problem_dir.name).group(1))

    title = meta(text, "Title")
    if not title:
        title_m = re.search(r"^#\s+\d+\.\s*(.+?)\s*$", text, re.M)
        title = title_m.group(1) if title_m else problem_dir.name.split("-", 1)[1].replace("-", " ").title()

    # The page draws its own header: drop the hidden metadata, the banner and the link row.
    body = re.sub(r"\A<!--.*?-->\s*", "", text, flags=re.S)
    body = re.sub(r"\A<picture>.*?</picture>\s*", "", body, flags=re.S)
    body = re.sub(r'\A<p align="center">.*?</p>\s*', "", body, flags=re.S)
    body = re.sub(r"^#\s+.*\n", "", body, count=1) if body.lstrip().startswith("# ") else body
    body = re.sub(r"^\*\*(Link|Difficulty|Topic):\*\*.*\n?", "", body, flags=re.M)
    body = re.sub(r"^> \[!(\w+)\]\s*$", lambda m: f"> **{ALERTS.get(m.group(1), m.group(1).title())}**\n>", body, flags=re.M)
    body = inline_figures(body, problem_dir)

    difficulty = meta(text, "Difficulty") or "Medium"
    slug = problem_dir.name.split("-", 1)[1]
    folder = f"{problem_dir.parent.name}/{problem_dir.name}"
    fig = FIGURES.get(folder, {})
    tip = re.search(r"^> \[!TIP\][ \t]*\n((?:>.*\n?)+)", text, re.M)
    return {
        "id": problem_dir.name,
        "num": num,
        "title": title,
        "difficulty": difficulty if difficulty in ("Easy", "Medium", "Hard") else "Medium",
        "tags": [t.strip() for t in meta(text, "Topic").split(",") if t.strip()],
        "link": meta(text, "Link"),
        "topic": problem_dir.parent.name,
        "topicName": topic_name(problem_dir.parent.name),
        "body": body.strip(),
        "code": solution.read_text(encoding="utf-8").strip() if solution.exists() else "",
        "lang": lang,
        "langs": langs,
        "slug": slug,
        "lists": lists_for(slug),
        "time": fig.get("time") or meta(text, "Time"),
        "space": fig.get("space") or meta(text, "Space"),
        "pattern": fig.get("pattern") or meta(text, "Pattern"),
        "tip": re.sub(r"^>\s?", "", tip.group(1), flags=re.M).strip() if tip else "",
    }


def main() -> None:
    problems = []
    for topic_dir in ROOT.iterdir():
        if not topic_dir.is_dir() or topic_dir.name.startswith((".", "_")) or topic_dir.name in ("review", "viz", "assets", "site"):
            continue
        for d in topic_dir.iterdir():
            if d.is_dir() and FOLDER.match(d.name):
                problems.append(load(d))

    def order(p):
        t = p["topic"]
        return (TOPIC_ORDER.index(t) if t in TOPIC_ORDER else len(TOPIC_ORDER), t, p["num"])

    problems.sort(key=order)
    payload = {
        "problems": problems,
        "neetcode": [{"cat": cat, "items": [{"num": n, "slug": sl, "title": t, "difficulty": d} for n, sl, t, d in items]}
                     for cat, items in NEETCODE_150],
        "blind": sorted(BLIND_75),
    }
    data = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    html = (HERE / "template.html").read_text(encoding="utf-8").replace("/*DATA*/", data)
    (HERE / "index.html").write_text(html, encoding="utf-8")
    print(f"Built review/index.html with {len(problems)} problems.")


if __name__ == "__main__":
    main()
