"""Figures for each problem, keyed by problem folder.

Each entry gives the banner facts and a dict of figure-name -> draw(theme).
Run `python viz/build.py` to write <problem>/assets/<name>-light.svg / -dark.svg.
"""

from functools import partial

from registry import problem
from svg import storyboard, Canvas


# ---------------------------------------------------------------------------
# 1. Two Sum
# ---------------------------------------------------------------------------
@problem("arrays/0001-two-sum", "O(n)", "O(n)", "Seen-it-before hash map",
         "At each number ask: have I already seen target - num? A hash map answers that in O(1).")
def two_sum():
    nums, target = [3, 2, 4], 6
    steps = [
        (0, [], None, "3 → 0", "6 − 3 = 3 is not in seen yet", "store 3 → 0"),
        (1, [(3, 0)], None, "2 → 1", "6 − 2 = 4 is not in seen", "store 2 → 1"),
        (2, [(3, 0), (2, 1)], 2, None, "6 − 4 = 2 is in seen, at index 1", "return [1, 2]"),
    ]

    def row(i, seen, hit, new, need, verdict):
        def draw(c: Canvas, x, y, w, h):
            ay = y + 46
            fills = {k: "cell" for k in range(len(nums))}
            fills[i] = "acc_soft"
            strokes = {i: "acc"}
            if hit is not None:
                j = dict(seen)[hit]
                fills[j], strokes[j] = "green_soft", "green"
            c.array(x, ay, nums, cell=54, fills=fills, strokes=strokes)
            c.pointer(x + i * 54 + 27, ay, "i", "acc")
            mx = x + 200
            c.rich(mx, y + 48, [("num = ", "mute", 500, True), (str(nums[i]), "acc", 700, True)], size=16)
            c.text(mx, y + 76, need, size=15, fill="ink")
            c.text(mx, y + 104, ("✓ " if hit is not None else "→ ") + verdict, size=15,
                   fill="green" if hit is not None else "blue", weight=700)
            shown = seen + ([(nums[i], i)] if new else [])
            c.hashmap(x + w - 170, y + 16, shown, highlight=hit, new=nums[i] if new else None)
        return draw

    rows = [(f"i = {s[0]}", cap, row(*s)) for s, cap in zip(steps, [
        "Look for the partner of 3. Nothing stored yet, so remember 3 and move on.",
        "Partner of 2 would be 4. Not seen, so remember 2.",
        "Partner of 4 is 2, and 2 is already in the map. Done in one pass.",
    ])]
    rows.append(("Why check first", "Checking before storing is what stops 3 + 3 from matching itself at i = 0.",
                 lambda c, x, y, w, h: (
                     c.array(x, y + 40, nums, cell=54, fills={0: "acc_soft"}, strokes={0: "acc"}),
                     c.text(x + 200, y + 56, "If 3 were stored before the check,", size=15),
                     c.text(x + 200, y + 80, "6 − 3 = 3 would be found at index 0", size=15),
                     c.text(x + 200, y + 104, "→ wrong answer [0, 0]", size=15, fill="acc", weight=700)), 130))
    return {"walkthrough": partial(storyboard, title="nums = [3, 2, 4], target = 6", rows=rows, row_h=140)}


# ---------------------------------------------------------------------------
# 206. Reverse Linked List
# ---------------------------------------------------------------------------
@problem("linked-list/0206-reverse-linked-list", "O(n)", "O(1)", "prev / curr pointer flip",
         "Save the next node before you overwrite the pointer, then slide prev and curr forward.")
def reverse_list():
    keys = ["L", 1, 2, 3, "R"]
    gap, nw, nh = 124, 58, 44

    def draw_state(nxt, prev, curr, temp, flipped):
        def draw(c: Canvas, x, y, w, h):
            cy = y + 62
            pos = {k: x + 10 + i * gap for i, k in enumerate(keys)}
            for k in keys:
                none = k in ("L", "R")
                hi = k == curr
                c.rect(pos[k], cy, nw, nh, fill="bg" if none else ("acc_soft" if hi else "cell"),
                       stroke="acc" if hi else ("line" if none else "mute"), r=10, sw=2, dash=none)
                c.text(pos[k] + nw / 2, cy + nh / 2 + 6, "None" if none else str(k), size=14 if none else 18,
                       fill="mute" if none else "ink", weight=700, anchor="middle", mono=True)
            for a, b in nxt.items():
                col = "acc" if a == flipped else "mute"
                if keys.index(b) > keys.index(a):
                    c.arrow(pos[a] + nw + 4, cy + nh / 2, pos[b] - 4, cy + nh / 2, stroke=col, sw=2.5 if a == flipped else 2)
                else:
                    c.arrow(pos[a] - 4, cy + nh / 2, pos[b] + nw + 4, cy + nh / 2, stroke=col, sw=2.5 if a == flipped else 2)
            if prev is not None and prev == curr:
                pass
            if prev is not None:
                c.pointer(pos[prev] + nw / 2 - (14 if prev == curr else 0), cy, "prev", "blue")
            if curr is not None:
                c.pointer(pos[curr] + nw / 2, cy, "curr", "acc")
            if temp is not None:
                c.pointer(pos[temp] + nw / 2, cy + nh, "temp", "green", up=False)
        return draw

    rows = [
        ("Start", "prev is None, curr is the head. Every arrow points forward.",
         draw_state({1: 2, 2: 3, 3: "R"}, "L", 1, None, None)),
        ("Node 1", "Save temp = 2, flip 1 to point at prev (None), then slide prev and curr forward.",
         draw_state({1: "L", 2: 3, 3: "R"}, 1, 2, 2, 1)),
        ("Node 2", "Save temp = 3, flip 2 to point back at 1, slide forward.",
         draw_state({1: "L", 2: 1, 3: "R"}, 2, 3, 3, 2)),
        ("Node 3", "Save temp = None, flip 3 back at 2. curr is now None, so the loop stops.",
         draw_state({1: "L", 2: 1, 3: 2}, 3, "R", "R", 3)),
    ]

    def result(c: Canvas, x, y, w, h):
        cy = y + 40
        vals = [3, 2, 1]
        for i, v in enumerate(vals):
            px = x + 10 + i * gap
            c.rect(px, cy, nw, nh, fill="green_soft" if i == 0 else "cell", stroke="green" if i == 0 else "mute", r=10, sw=2)
            c.text(px + nw / 2, cy + nh / 2 + 6, str(v), size=18, weight=700, anchor="middle", mono=True)
            c.arrow(px + nw + 4, cy + nh / 2, px + gap - 4, cy + nh / 2, stroke="mute")
        px = x + 10 + 3 * gap
        c.rect(px, cy, nw, nh, fill="bg", stroke="line", r=10, sw=2, dash=True)
        c.text(px + nw / 2, cy + nh / 2 + 6, "None", size=14, fill="mute", weight=700, anchor="middle", mono=True)
        c.pointer(x + 10 + nw / 2, cy, "return prev", "green")
        c.text(x + 10, cy + nh + 32, "Read left to right: the list is reversed.", size=15, fill="mute")

    rows.append(("Result", "prev sits on the old tail, which is the new head.", result, 130))
    return {"walkthrough": partial(storyboard, title="head = 1 → 2 → 3 → None", rows=rows, row_h=150)}


# ---------------------------------------------------------------------------
# 105. Construct Binary Tree from Preorder and Inorder Traversal
# ---------------------------------------------------------------------------
@problem("trees/0105-construct-binary-tree-from-preorder-and-inorder-traversal", "O(n)", "O(n)",
         "Root from preorder, split by inorder",
         "Preorder tells you what to build next; inorder tells you how to split the rest.")
def build_tree():
    order = [9, 3, 15, 20, 7]               # inorder: x position of each node
    depth = {3: 0, 9: 1, 20: 1, 15: 2, 7: 2}
    edges = [(3, 9), (3, 20), (20, 15), (20, 7)]

    def tree_at(c: Canvas, x, y, built, current, fill_role="acc_soft", stroke_role="acc"):
        nodes = {v: (x + 24 + order.index(v) * 58, y + 34 + depth[v] * 56, str(v)) for v in order}
        ghost = [v for v in order if v not in built and v not in current]
        fills = {v: fill_role for v in current}
        strokes = {v: stroke_role for v in current}
        c.tree(nodes, edges, r=20, fills=fills, strokes=strokes, ghost=ghost)

    def split_row(pre, ino, root, built):
        def draw(c: Canvas, x, y, w, h):
            ax = x + 86
            m = ino.index(root)
            pf = {0: "acc_soft"} | {k: "blue_soft" for k in range(1, m + 1)} | {k: "green_soft" for k in range(m + 1, len(pre))}
            ps = {0: "acc"}
            inf = {m: "acc_soft"} | {k: "blue_soft" for k in range(m)} | {k: "green_soft" for k in range(m + 1, len(ino))}
            c.array(ax, y + 30, pre, cell=46, fills=pf, strokes=ps, name="preorder")
            c.array(ax, y + 104, ino, cell=46, fills=inf, strokes={m: "acc"}, name="inorder")
            lx = ax + 5 * 46 + 14
            if m:
                c.text(ax + m * 46 / 2, y + 192, "left", size=13, fill="blue", weight=700, anchor="middle")
            if m < len(ino) - 1:
                c.text(ax + (m + 1 + len(ino)) * 46 / 2, y + 192, "right", size=13, fill="green", weight=700, anchor="middle")
            tree_at(c, x + w - 300, y + 16, built, [root])
            _ = lx
        return draw

    def leaves(c: Canvas, x, y, w, h):
        ax = x + 86
        c.array(ax, y + 30, [3, 9, 20, 15, 7], cell=46, fills={k: "green_soft" for k in range(5)}, name="preorder")
        c.array(ax, y + 104, order, cell=46, fills={k: "green_soft" for k in range(5)}, name="inorder")
        c.text(ax, y + 192, "inorder index = left-to-right position", size=13, fill="mute")
        tree_at(c, x + w - 300, y + 8, [3, 9, 20], [15, 7], fill_role="green_soft", stroke_role="green")

    rows = [
        ("Whole tree", "preorder[0] = 3 is the root. 3 sits at inorder index 1, so 1 value goes left and 3 go right.",
         split_row([3, 9, 20, 15, 7], [9, 3, 15, 20, 7], 3, [])),
        ("Right side", "Recurse on preorder [20, 15, 7] and inorder [15, 20, 7]. Root 20 splits 15 to the left and 7 to the right.",
         split_row([20, 15, 7], [15, 20, 7], 20, [3, 9])),
        ("Leaves", "9, 15 and 7 each get a one-value slice, so each is a leaf. Every value is placed once.",
         leaves),
    ]
    return {"walkthrough": partial(storyboard, title="preorder = [3, 9, 20, 15, 7], inorder = [9, 3, 15, 20, 7]",
                                   rows=rows, row_h=210)}
