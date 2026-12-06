"""One-time converter: old-style problem READMEs -> the illustrated layout.

Usage (from the repo root):
    python viz/convert.py          # converts every README not yet converted

Keeps every section's text. Adds the banner, the walkthrough figure, GitHub
callouts for the key idea / pattern / notes, and folds traces and brute-force
detours into <details>. Already converted READMEs (starting with <!--) are skipped.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import figures, figs_arrays, figs_dp, figs_lists_trees, figs_misc  # noqa: E401,F401,E402
from registry import FIGURES, ROOT, read_meta  # noqa: E402

CODE_HEADS = ("Approach (your solution)", "Walkthrough of the Code", "Your Approach", "Approach 1")


def picture(name: str, alt: str) -> str:
    return (f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">\n'
            f'  <img alt="{alt}" src="assets/{name}-light.svg" width="100%">\n</picture>')


def quote(kind: str, text: str) -> str:
    return f"> [!{kind}]\n" + "\n".join("> " + ln if ln.strip() else ">" for ln in text.strip().splitlines())


def summary(text: str) -> str:
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text.strip())
    return f"<b>{text}</b>"


def fold(title: str, body: str) -> str:
    return f"<details>\n<summary>{summary(title)}</summary>\n\n{body.strip()}\n\n</details>"


def split(text: str, level: str):
    """Split markdown into (heading, body) pairs at the given heading level ('##' or '###')."""
    parts = re.split(rf"^{level} (.+)$", text, flags=re.M)
    head = parts[0]
    return head, [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]


def fold_traces(body: str) -> str:
    head, subs = split(body, "###")
    out = [head.strip()]
    for h, b in subs:
        if h.lower().startswith("trace"):
            out.append(fold(h, b))
        else:
            out.append(f"### {h}\n\n{b.strip()}")
    return "\n\n".join(x for x in out if x.strip())


def notes(body: str) -> str:
    b = body.strip()
    m = re.fullmatch(r"_\((.*)\)_", b, flags=re.S)
    if m:
        inner = " ".join(m.group(1).split())
        inner = re.sub(r"^(fill in[^—:(]*|worth reflecting on here)[—:]?\s*(e\.g\.\s*)?", "", inner).strip(" —:")
        inner = inner[:1].upper() + inner[1:] if inner else ""
        return quote("WARNING", f"**What tripped me up:** _not written yet._ {inner}".rstrip())
    return quote("WARNING", "**What tripped me up:**\n\n" + b)


def pattern(body: str) -> str:
    paras = body.strip().split("\n\n", 1)
    first = quote("IMPORTANT", paras[0])
    return first + ("\n\n" + paras[1].strip() if len(paras) > 1 else "")


def convert(folder: str) -> str:
    entry = FIGURES[folder]
    meta = read_meta(folder)
    text = (ROOT / folder / "README.md").read_text(encoding="utf-8")
    _, sections = split(text, "##")
    num, title = meta["num"], meta["title"]

    figure = (f"## See it work\n\n{picture('walkthrough', f'Step-by-step walkthrough of {num}. {title}')}"
              + (f"\n\n{entry['caption']}" if entry["caption"] else ""))
    tip = quote("TIP", entry["tip"])

    out = [
        f"<!--\nTitle: {title}\nDifficulty: {meta['difficulty']}\nTopic: {', '.join(meta['tags'])}\nLink: {meta['link']}\n-->",
        picture("banner", f"{num}. {title} · {meta['difficulty']} · {entry['time']} time, {entry['space']} space"),
        '<p align="center">\n'
        f'  <a href="{meta["link"]}"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;\n'
        '  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;\n'
        '  <a href="../../README.md"><b>All problems</b></a>\n</p>',
    ]
    has_idea = any("Key Insight" in h or "Key Property" in h for h, _ in sections)
    placed = False
    for h, body in sections:
        is_code = h.startswith(CODE_HEADS)
        if is_code and not placed:
            if not has_idea:
                out.append(f"## The idea\n\n{tip}")
            out.append(figure)
            placed = True
        if h == "Problem":
            out.append(f"## The problem\n\n{body.strip()}")
        elif "Brute Force" in h:
            out.append(fold("Brute force, and why we don't stop there", body))
        elif "Key Insight" in h or "Key Property" in h:
            out.append(f"## The idea\n\n{tip}\n\n{fold_traces(body)}")
            if not placed:
                out.append(figure)
                placed = True
        elif is_code:
            name = "The code" if not h.startswith("Approach 1") else h.replace(" — ", ": ").replace("your solution", "my solution")
            out.append(f"## {name}\n\n{fold_traces(body)}")
        elif h.startswith("Pattern to Remember"):
            out.append(f"## Pattern to remember\n\n{pattern(body)}")
        elif h.startswith("Edge Cases"):
            out.append(f"## Edge cases\n\n{body.strip()}")
        elif h.startswith("What I Got Wrong"):
            out.append(f"## My notes\n\n{notes(body)}")
        else:
            h2 = h.replace(" — ", ": ").replace("your solution", "my solution")
            out.append(f"## {h2}\n\n{fold_traces(body)}")
    if not placed:
        out.insert(4, figure)
    return "\n\n".join(s.strip() for s in out) + "\n"


def main():
    done = 0
    for folder in FIGURES:
        path = ROOT / folder / "README.md"
        if path.read_text(encoding="utf-8").startswith("<!--"):
            continue
        path.write_text(convert(folder), encoding="utf-8")
        done += 1
    print(f"Converted {done} READMEs.")


if __name__ == "__main__":
    main()
