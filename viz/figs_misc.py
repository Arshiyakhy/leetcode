"""Figures: graphs, greedy / math, stacks."""

from functools import partial

from registry import problem
from svg import Canvas, storyboard


def say(c: Canvas, x, y, lines):
    for k, (s, col, wt) in enumerate(lines):
        c.text(x, y + k * 26, s, size=15, fill=col, weight=wt)


# ---------------------------------------------------------------------------
@problem("graphs/0200-number-of-islands", "O(m × n)", "O(m × n)", "Flood fill each new island",
         "Scan every cell. Each time you hit unvisited land, that's a new island: count it, then DFS to sink all land connected to it.")
def islands():
    grid = ["11000", "11000", "00100", "00011"]
    groups = [[(0, 0), (0, 1), (1, 0), (1, 1)], [(2, 2)], [(3, 3), (3, 4)]]
    cols = ["blue", "green", "acc"]

    def row(k, note):
        def draw(c: Canvas, x, y, w, h):
            cell = 44
            fills, strokes, inks = {}, {}, {}
            rows = [[ch for ch in r] for r in grid]
            for g in range(k + 1):
                for rc in groups[g]:
                    fills[rc] = cols[g] + "_soft"
                    inks[rc] = cols[g]
            start = groups[k][0]
            strokes[start] = cols[k]
            for r in range(4):
                for cc in range(5):
                    if grid[r][cc] == "0":
                        inks[(r, cc)] = "mute"
            c.grid(x, y + 22, rows, cell=cell, fills=fills, strokes=strokes, inks=inks, size=16, labels=False)
            say(c, x + 5 * cell + 36, y + 58, note)
        return draw

    rows = [("Island 1", "(0, 0) is land: islands = 1. DFS spreads up, down, left and right and sinks all 4 connected cells (sets them to 0).",
             row(0, [("dfs(0, 0) sinks 4 cells", "blue", 700), ("islands = 1", "ink", 500)])),
            ("Island 2", "Coloured cells are already sunk, so the scan skips them and finds (2, 2), a lone 1.",
             row(1, [("dfs(2, 2) sinks 1 cell", "green", 700), ("islands = 2", "ink", 500)])),
            ("Island 3", "(3, 3) starts the last island; DFS also reaches (3, 4). The outlined cell is where each DFS starts.",
             row(2, [("dfs(3, 3) sinks 2 cells", "acc", 700), ("✓ islands = 3", "green", 700)]))]
    return {"walkthrough": partial(storyboard, title="grid with 3 islands (LeetCode example 2)", rows=rows, row_h=212)}


# ---------------------------------------------------------------------------
@problem("graphs/0787-cheapest-flights-within-k-stops", "O(k · E)", "O(n)", "Bellman-Ford, k + 1 rounds",
         "Round i finds the cheapest price using at most i + 1 flights. Relax every edge from a copy of last round's prices, k + 1 times.")
def cheapest_flights():
    pos = {0: (40, 95), 1: (170, 30), 2: (170, 160), 3: (300, 95)}
    edges = [(0, 1, 100), (1, 2, 100), (2, 0, 100), (1, 3, 600), (2, 3, 200)]

    def row(prices, used, note):
        def draw(c: Canvas, x, y, w, h):
            r = 22
            for s, d, p in edges:
                (x1, y1), (x2, y2) = pos[s], pos[d]
                dx, dy = x2 - x1, y2 - y1
                L = (dx * dx + dy * dy) ** 0.5
                ux, uy = dx / L, dy / L
                hot = (s, d) in used
                c.arrow(x + x1 + ux * r, y + y1 + uy * r, x + x2 - ux * (r + 2), y + y2 - uy * (r + 2),
                        stroke="acc" if hot else "line", sw=2.5 if hot else 1.6)
                mx, my = x + (x1 + x2) / 2 - uy * 14, y + (y1 + y2) / 2 + ux * 14
                c.text(mx, my + 4, str(p), size=12, fill="acc" if hot else "mute", weight=700, anchor="middle", mono=True)
            for n, (px, py) in pos.items():
                known = prices[n] != "∞"
                col = "green" if n == 3 and known else "blue"
                c.circle(x + px, y + py, r, fill=col + "_soft" if known else "cell", stroke=col if known else "line")
                c.text(x + px, y + py + 6, str(n), size=16, weight=700, anchor="middle", mono=True)
            c.array(x + 410, y + 64, prices, cell=56, name="", fills={k: "blue_soft" for k, v in enumerate(prices) if v != "∞"})
            c.text(x + 410, y + 54, "prices", size=13, fill="mute", weight=600, mono=True)
            say(c, x + 410, y + 160, note)
        return draw

    rows = [("Start", "Only the source has a price.", row(["0", "∞", "∞", "∞"], [], [("prices[src] = 0", "blue", 700)])),
            ("Round 1", "Using 1 flight: 0 → 1 costs 100.", row(["0", "100", "∞", "∞"], [(0, 1)], [("0 → 1: 100", "acc", 700)])),
            ("Round 2", "Using 2 flights (1 stop): 1 → 2 is 200 and 1 → 3 is 700. 0→1→2→3 = 400 would need 2 stops.",
             row(["0", "100", "200", "700"], [(1, 2), (1, 3)], [("✓ prices[3] = 700", "green", 700)]))]
    return {"walkthrough": partial(storyboard, title="n = 4, src = 0, dst = 3, k = 1", rows=rows, row_h=210)}


# ---------------------------------------------------------------------------
@problem("greedy/0056-merge-intervals", "O(n log n)", "O(n)", "Sort by start, extend or append",
         "After sorting by start, an interval overlaps the last merged one exactly when start ≤ last end. Then just extend the end.")
def merge_intervals():
    ivs = [(1, 3), (2, 6), (8, 10), (15, 18)]
    unit = 30

    def axis(c, x, y):
        c.line(x, y, x + 19 * unit, y, stroke="mute", sw=1.2)
        for v in range(0, 19, 3):
            c.line(x + v * unit, y, x + v * unit, y + 6, stroke="mute", sw=1.2)
            c.text(x + v * unit, y + 20, str(v), size=11, fill="mute", anchor="middle", mono=True)

    def bar(c, x, y, a, b, col, label=True):
        c.rect(x + a * unit, y, (b - a) * unit, 22, fill="cell" if col == "mute" else col + "_soft", stroke=col, r=6, sw=1.5)
        if label:
            c.text(x + (a + b) / 2 * unit, y + 16, f"[{a}, {b}]", size=12, fill=col, weight=700, anchor="middle", mono=True)

    def sorted_row(c: Canvas, x, y, w, h):
        for k, (a, b) in enumerate(ivs):
            bar(c, x, y + 20 + k * 28, a, b, "blue" if k < 2 else "mute")
        axis(c, x, y + 136)

    def merged_row(c: Canvas, x, y, w, h):
        for k, (a, b) in enumerate(ivs):
            bar(c, x, y + 20 + k * 28, a, b, "acc" if k < 2 else "mute")
        bar(c, x, y + 20 + 4 * 28 + 4, 1, 6, "green")
        axis(c, x, y + 168)

    def result_row(c: Canvas, x, y, w, h):
        for a, b in [(1, 6), (8, 10), (15, 18)]:
            bar(c, x, y + 24, a, b, "green")
        axis(c, x, y + 60)

    rows = [("Sorted", "Sort by start so overlapping intervals end up next to each other.", sorted_row, 172),
            ("Overlap", "[2, 6] starts at 2 ≤ 3, the end of [1, 3]. Merge: end becomes max(3, 6) = 6.", merged_row, 204),
            ("Result", "8 > 6 and 15 > 10, so those are appended as new intervals.", result_row, 100)]
    return {"walkthrough": partial(storyboard, title="intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]", rows=rows)}


# ---------------------------------------------------------------------------
@problem("greedy/0066-plus-one", "O(n)", "O(1)", "Carry from the right",
         "Add from the last digit. A digit below 9 just goes up by 1 and you're done; a 9 becomes 0 and the carry moves left.")
def plus_one():
    def row(before, after, i, note, grow=False):
        def draw(c: Canvas, x, y, w, h):
            fills = {i: "acc_soft"} if i is not None else {}
            strokes = {i: "acc"} if i is not None else {}
            c.array(x + 70, y + 34, before, cell=54, name="before", fills=fills, strokes=strokes)
            ox = x + 70 - (54 if grow else 0)
            gf = {k: "green_soft" for k in range(len(after))}
            c.array(ox + 54 * (1 if grow else 0) - (54 if grow else 0) + (0 if not grow else 0), y + 112, after, cell=54,
                    index=False, fills=gf, name="" if grow else "after")
            if grow:
                c.text(ox - 12 + 0, y + 140, "after", size=14, fill="mute", anchor="end", mono=True)
            say(c, x + 70 + 4 * 54 + 30, y + 60, note)
        return draw

    rows = [("[1, 2, 9]", "9 + 1 = 10: write 0 and carry. Then 2 < 9 becomes 3 and we return.",
             row([1, 2, 9], [1, 3, 0], 1, [("9 → 0, carry", "acc", 700), ("2 → 3, return", "green", 700)])),
            ("[9, 9]", "Every digit is 9, so all become 0 and the carry falls off the front: prepend a 1.",
             row([9, 9], [1, 0, 0], None, [("all 9s → [0, 0]", "acc", 700), ("[1] + digits", "green", 700)], grow=True))]
    return {"walkthrough": partial(storyboard, title="digits + 1, right to left", rows=rows, row_h=170)}


# ---------------------------------------------------------------------------
@problem("greedy/0073-set-matrix-zeroes", "O(m · n)", "O(m + n)", "Record first, zero second",
         "Don't zero while scanning or new zeros spread. First record which rows and columns contain a 0, then zero them in a second pass.")
def set_zeroes():
    m = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]

    def scan(c: Canvas, x, y, w, h):
        fills = {(r, cc): "acc_soft" for r in range(3) for cc in range(4) if m[r][cc] == 0}
        strokes = {k: "acc" for k in fills}
        c.grid(x + 20, y + 32, [[str(v) for v in r] for r in m], cell=48, fills=fills, strokes=strokes, labels=True, size=17)
        say(c, x + 260, y + 50, [("zero_rows = {0}", "blue", 700), ("zero_cols = {0, 3}", "blue", 700)])

    def apply(c: Canvas, x, y, w, h):
        res = [[0 if (r == 0 or cc in (0, 3)) else m[r][cc] for cc in range(4)] for r in range(3)]
        fills = {(r, cc): "blue_soft" for r in range(3) for cc in range(4) if r == 0 or cc in (0, 3)}
        c.grid(x + 20, y + 32, [[str(v) for v in r] for r in res], cell=48, fills=fills, labels=True, size=17)
        say(c, x + 260, y + 50, [("row in zero_rows or", "ink", 500), ("col in zero_cols → 0", "ink", 500)])

    rows = [("Pass 1", "Find every 0 and remember its row and column. Change nothing yet.", scan, 200),
            ("Pass 2", "Zero every cell whose row or column was recorded.", apply, 200)]
    return {"walkthrough": partial(storyboard, title="matrix = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]", rows=rows)}


# ---------------------------------------------------------------------------
@problem("stacks-queues/0020-valid-parentheses", "O(n)", "O(n)", "Stack of open brackets",
         "Push every opener. A closer must match the opener on top of the stack, which is the most recent one still open.")
def valid_parens():
    def film(s, states, notes, fail_at=None):
        def draw(c: Canvas, x, y, w, h):
            colw = 94
            for k, ch in enumerate(s):
                cx = x + k * colw
                bad = k == fail_at
                c.rect(cx + 18, y + 18, 40, 34, fill="acc_soft" if bad else "cell", stroke="acc" if bad else "line", r=8)
                c.text(cx + 38, y + 41, ch, size=19, weight=700, anchor="middle", mono=True)
                c.text(cx + 38, y + 72, notes[k], size=12, fill="acc" if bad else "mute", weight=600, anchor="middle")
                c.stack(cx + 10, y + 200, states[k], w=56, ch=26, cap=4)
        return draw

    good = "([]{})"
    gs = [["("], ["(", "["], ["("], ["(", "{"], ["("], []]
    gn = ["push", "push", "pop [", "push", "pop {", "pop ("]
    rows = [("Valid", "Each closer finds its partner on top. The stack ends empty, so the string is valid.",
             film(good, gs, gn), 236),
            ("Invalid", "\"(]\": the top is ( but ] needs [. Return False immediately.",
             film("(]", [["("], ["("]], ["push", "top ≠ ["], fail_at=1), 236)]
    return {"walkthrough": partial(storyboard, title='s = "([]{})" and s = "(]"', rows=rows)}


# ---------------------------------------------------------------------------
@problem("stacks-queues/0155-min-stack", "O(1)", "O(n)", "Second stack of minimums",
         "Keep a second stack whose top is always the current minimum. Push onto it only when the new value is ≤ its top, pop together.")
def min_stack():
    ops = ["push(-2)", "push(0)", "push(-3)", "getMin()", "pop()", "getMin()"]
    st = [[-2], [-2, 0], [-2, 0, -3], [-2, 0, -3], [-2, 0], [-2, 0]]
    mn = [[-2], [-2], [-2, -3], [-2, -3], [-2], [-2]]
    out = ["", "", "", "→ -3", "", "→ -2"]

    def draw(c: Canvas, x, y, w, h):
        colw = 108
        for k, op in enumerate(ops):
            cx = x + k * colw
            c.text(cx + 48, y + 30, op, size=13, weight=700, anchor="middle", mono=True)
            if out[k]:
                c.text(cx + 48, y + 50, out[k], size=14, fill="green", weight=700, anchor="middle", mono=True)
            c.stack(cx, y + 180, st[k], w=42, ch=26, cap=4)
            c.stack(cx + 54, y + 180, mn[k], w=42, ch=26, cap=4, fills={i: "blue_soft" for i in range(len(mn[k]))})
            c.text(cx + 21, y + 204, "stack", size=11, fill="mute", anchor="middle", mono=True)
            c.text(cx + 75, y + 204, "min", size=11, fill="blue", anchor="middle", mono=True)

    rows = [("Operations", "0 is not ≤ −2 so min skips it. pop() removes −3 from both stacks because it equals min's top.", draw, 226)]
    return {"walkthrough": partial(storyboard, title="push −2, 0, −3 · getMin · pop · getMin", rows=rows, cap_w=200)}
