"""
Send one LeetCode drill to your phone through ntfy (https://ntfy.sh).

Run by .github/workflows/drill.yml five times a day (9, 12, 3, 6 and 9 o'clock US Eastern).
Each push names a problem and links to its drill card on the notebook site, where it is revealed
step by step. Four slots out of five come from the NeetCode 150 problems you've solved and one
from the rest. Each group is walked in a shuffled order, so nothing repeats until all of them
have come up.

    NTFY_TOPIC=<your topic> python drill/send.py            # sends only at a drill time
    NTFY_TOPIC=<your topic> python drill/send.py --now      # sends right away
    python drill/send.py --dry-run --now                    # prints what it would send
    python drill/send.py --problem 518                      # sends one given problem
    python drill/send.py --random 3                         # sends 3 random ones (for testing)
"""
from __future__ import annotations

import json
import os
import random
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "viz"))
from lists import lists_for  # noqa: E402

SITE = "https://arshiyakhy.github.io/leetcode/"
HOURS = [9, 12, 15, 18, 21]          # local drill times
BEYOND_SLOT = 2                      # the 3 PM push comes from Beyond the 150
FOLDER = re.compile(r"^(\d+)-(.+)$")


def new_york(now: datetime) -> datetime:
    """`now` in US Eastern time, using the US daylight-saving rule (second Sunday of March to
    first Sunday of November, switching at 2 AM local), so no time zone database is needed."""
    def sunday(year, month, nth):
        d = datetime(year, month, 1, tzinfo=timezone.utc)
        return d + timedelta(days=(6 - d.weekday()) % 7 + 7 * (nth - 1))
    y = now.year
    dst_start = sunday(y, 3, 2) + timedelta(hours=7)    # 2 AM EST = 07:00 UTC
    dst_end = sunday(y, 11, 1) + timedelta(hours=6)     # 2 AM EDT = 06:00 UTC
    offset = -4 if dst_start <= now < dst_end else -5
    return now.astimezone(timezone(timedelta(hours=offset)))


def meta(text: str, key: str) -> str:
    m = re.search(rf"^{key}:\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def teaser(text: str) -> str:
    """First paragraph of 'The problem', as plain text."""
    m = re.search(r"^## The problem\s*\n+(.+?)(?:\n\n|\n#|\Z)", text, re.M | re.S)
    if not m:
        return ""
    s = m.group(1)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"[`*_]", "", s).replace("\n", " ").strip()
    return s if len(s) <= 220 else s[:217].rsplit(" ", 1)[0] + "…"


def problems() -> list[dict]:
    out = []
    for d in sorted(ROOT.glob("*/*/README.md")):
        m = FOLDER.match(d.parent.name)
        if not m or d.parent.parent.name in ("viz", "review", "drill", "assets"):
            continue
        text = d.read_text(encoding="utf-8")
        slug = m.group(2)
        out.append({
            "id": d.parent.name, "num": int(m.group(1)), "slug": slug,
            "title": meta(text, "Title") or slug.replace("-", " ").title(),
            "difficulty": meta(text, "Difficulty") or "Medium",
            "topic": (meta(text, "Topic").split(",") or [""])[0].strip(),
            "neetcode": "NeetCode 150" in lists_for(slug),
            "teaser": teaser(text),
        })
    return out


def nth_in_cycle(group: list[dict], n: int, name: str) -> dict:
    """The n-th pick from `group`, walking a fresh shuffle each time the group is used up."""
    ids = sorted(p["id"] for p in group)
    cycle, pos = divmod(n, len(ids))
    order = random.Random(f"{name}-{cycle}").sample(ids, len(ids))
    if cycle and pos == 0:   # don't repeat across the seam between two shuffles
        prev = random.Random(f"{name}-{cycle - 1}").sample(ids, len(ids))
        if order[0] == prev[-1] and len(ids) > 1:
            order[0], order[1] = order[1], order[0]
    return next(p for p in group if p["id"] == order[pos])


def slot_now(now: datetime) -> int | None:
    """Index of the drill slot this run belongs to, or None when it isn't a drill time.

    The workflow fires at :03 past both possible UTC hours (daylight time and standard time);
    a run counts only if it is within 50 minutes after a drill hour in New York time, so the
    other copy, an hour off, does nothing. GitHub can start scheduled runs late, hence the margin."""
    local = new_york(now)
    for i, h in enumerate(HOURS):
        start = local.replace(hour=h, minute=0, second=0, microsecond=0)
        if timedelta(0) <= local - start < timedelta(minutes=50):
            return (local.date() - datetime(2026, 1, 1).date()).days * len(HOURS) + i
    return None


def pick(slot: int, probs: list[dict]) -> dict:
    nc = [p for p in probs if p["neetcode"]]
    rest = [p for p in probs if not p["neetcode"]]
    per_day = len(HOURS)
    day, i = divmod(slot, per_day)
    if i == BEYOND_SLOT and rest:
        return nth_in_cycle(rest, day, "beyond")
    nc_per_day = per_day - (1 if rest else 0)
    k = day * nc_per_day + (i if i < BEYOND_SLOT or not rest else i - 1)
    return nth_in_cycle(nc, k, "neetcode")


def message(p: dict, label: str) -> dict:
    which = "NeetCode 150" if p["neetcode"] else "Beyond the 150"
    body = f"{p['difficulty']} · {p['topic']} · {which}\n\n{p['teaser']}\n\nBefore you open it: which pattern, and what time and space?"
    return {
        "title": f"{label} · {p['num']}. {p['title']}",
        "message": body,
        "tags": ["brain"],
        "click": f"{SITE}#drill/{p['id']}",
        "actions": [
            {"action": "view", "label": "Start the lesson", "url": f"{SITE}#drill/{p['id']}", "clear": True},
            {"action": "view", "label": "Random lesson", "url": f"{SITE}#drill", "clear": True},
        ],
    }


def send(msg: dict, dry: bool) -> None:
    if dry:
        print(json.dumps(msg, indent=2, ensure_ascii=False))
        return
    topic = os.environ.get("NTFY_TOPIC", "").strip()
    if not topic:
        raise SystemExit("NTFY_TOPIC is not set.")
    req = urllib.request.Request("https://ntfy.sh/", data=json.dumps({"topic": topic, **msg}).encode("utf-8"),
                                 headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"Sent {msg['title']} (HTTP {r.status})")


def main() -> int:
    argv = sys.argv[1:]
    args = set(argv)
    dry = "--dry-run" in args
    opt = lambda name: argv[argv.index(name) + 1] if argv.index(name) + 1 < len(argv) else ""
    probs = problems()
    if "--problem" in args:
        want = opt("--problem").strip()
        p = next((p for p in probs if str(p["num"]) == want.lstrip("0") or want in (p["id"], p["slug"])), None)
        if not p:
            raise SystemExit(f"No problem matches {want!r}.")
        send(message(p, "Drill"), dry)
        return 0
    if "--random" in args:
        n = max(1, min(5, int(opt("--random") or 1)))
        for i, p in enumerate(random.sample(probs, n)):
            send(message(p, f"Test drill {i + 1}/{n}"), dry)
        return 0
    now = datetime.now(timezone.utc)
    slot = slot_now(now)
    if slot is None:
        if "--now" not in args:
            print(f"Not a drill time in New York ({new_york(now):%H:%M}); nothing sent.")
            return 0
        local = new_york(now)
        nearest = min(range(len(HOURS)), key=lambda i: abs(local.hour + local.minute / 60 - HOURS[i]))
        slot = (local.date() - datetime(2026, 1, 1).date()).days * len(HOURS) + nearest
    p = pick(slot, probs)
    send(message(p, f"Drill {slot % len(HOURS) + 1}/5"), dry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
