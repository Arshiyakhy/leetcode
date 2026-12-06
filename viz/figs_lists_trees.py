"""Figures: linked lists and trees."""

from functools import partial

from registry import problem
from svg import Canvas, storyboard


def say(c: Canvas, x, y, lines):
    for k, (s, col, wt) in enumerate(lines):
        c.text(x, y + k * 26, s, size=15, fill=col, weight=wt)


def badge(c: Canvas, x, y, s, col="blue"):
    w = len(s) * 8 + 14
    c.rect(x - w / 2, y - 11, w, 22, fill=col + "_soft", stroke=col, r=11, sw=1.2)
    c.text(x, y + 5, s, size=12, fill=col, weight=700, anchor="middle", mono=True)


# ---------------------------------------------------------------------------
@problem("linked-list/0019-remove-nth-node-from-end-of-list", "O(n)", "O(1)", "Count, then unlink",
         "The nth from the end is index N - n from the front. Count N in one pass, walk to the node just before it, and skip over it.")
def remove_nth():
    vals = [1, 2, 3, 4, 5]

    def count(c: Canvas, x, y, w, h):
        xs = c.nodes(x, y + 44, vals)
        c.span(0, y + 96, xs[0] - 26, xs[4] + 26, "N = 5 nodes", "blue")

    def find(c: Canvas, x, y, w, h):
        xs = c.nodes(x, y + 44, vals, fills={3: "acc_soft", 2: "blue_soft"}, strokes={3: "acc", 2: "blue"})
        c.pointer(xs[2], y + 44, "cur", "blue")
        c.pointer(xs[3], y + 44, "remove", "acc")
        c.text(x, y + 120, "removeIndex = N − n = 5 − 2 = 3, so stop at index 2", size=15, fill="ink")

    def unlink(c: Canvas, x, y, w, h):
        xs = c.nodes(x, y + 54, vals, links={0: 1, 1: 2, 3: 4, 4: 5}, fills={3: "bg"}, strokes={3: "line"}, dash=(3,))
        c.arrow(xs[2], y + 52, xs[4], y + 52, stroke="green", sw=2.5, curve=-34)
        c.text(x, y + 124, "cur.next = cur.next.next → [1, 2, 3, 5]", size=15, fill="green", weight=700)

    rows = [("Pass 1", "Walk the whole list once just to count the nodes.", count),
            ("Find", "The 2nd from the end is index 3 (value 4). Stop on the node before it.", find),
            ("Pass 2", "Point 3 straight at 5. Node 4 is no longer reachable.", unlink)]
    return {"walkthrough": partial(storyboard, title="head = [1, 2, 3, 4, 5], n = 2", rows=rows, row_h=140)}


# ---------------------------------------------------------------------------
@problem("linked-list/0021-merge-two-sorted-lists", "O(m + n)", "O(m + n)", "Take the smaller head, recurse",
         "Whichever head is smaller goes first; its next is the merge of everything that's left. Recursion builds the list for you.")
def merge_lists():
    def cmp(l1, l2, take, note):
        def draw(c: Canvas, x, y, w, h):
            f1 = {0: "blue_soft"} if take == 1 else {}
            s1 = {0: "blue"} if take == 1 else {}
            f2 = {0: "green_soft"} if take == 2 else {}
            s2 = {0: "green"} if take == 2 else {}
            c.text(x, y + 40, "list1", size=13, fill="blue", weight=700, mono=True)
            c.nodes(x + 56, y + 20, l1, fills=f1, strokes=s1, gap=88)
            c.text(x, y + 100, "list2", size=13, fill="green", weight=700, mono=True)
            c.nodes(x + 56, y + 80, l2, fills=f2, strokes=s2, gap=88)
            say(c, x + 56 + 4 * 88 + 10, y + 50, note)
        return draw

    def result(c: Canvas, x, y, w, h):
        vals = [1, 1, 2, 3, 4, 4]
        src = [1, 2, 1, 2, 1, 2]
        f = {i: ("blue_soft" if s == 1 else "green_soft") for i, s in enumerate(src)}
        st = {i: ("blue" if s == 1 else "green") for i, s in enumerate(src)}
        c.nodes(x, y + 36, vals, fills=f, strokes=st, gap=88)
        c.text(x, y + 108, "Blue came from list1, green from list2.", size=14, fill="mute")

    rows = [("Call 1", "1 vs 1: list1's head is ≤, so it goes first. Its next is merge(2→4, 1→3→4).",
             cmp([1, 2, 4], [1, 3, 4], 1, [("1 ≤ 1", "ink", 500), ("take list1", "blue", 700)])),
            ("Call 2", "2 vs 1: list2's head is smaller, it goes next.",
             cmp([2, 4], [1, 3, 4], 2, [("2 > 1", "ink", 500), ("take list2", "green", 700)])),
            ("Result", "When one list runs out, the other one is returned whole.", result, 130)]
    return {"walkthrough": partial(storyboard, title="list1 = 1 → 2 → 4, list2 = 1 → 3 → 4", rows=rows, row_h=150)}


# ---------------------------------------------------------------------------
@problem("linked-list/0141-linked-list-cycle", "O(n)", "O(1)", "Slow and fast pointers (Floyd)",
         "Move slow one step and fast two. With no cycle fast falls off the end; with a cycle fast laps slow and they meet.")
def has_cycle():
    vals = [3, 2, 0, -4]

    def row(s, f, note, meet=False):
        def draw(c: Canvas, x, y, w, h):
            fills, strokes = {}, {}
            for i, col in ((s, "blue"), (f, "acc")):
                fills[i], strokes[i] = col + "_soft", col
            if meet:
                fills[s], strokes[s] = "green_soft", "green"
            xs = c.nodes(x, y + 46, vals, none_end=False, fills=fills, strokes=strokes)
            c.arrow(xs[3], y + 46 + 42, xs[1], y + 46 + 42, stroke="mute", sw=2, curve=-30)
            marks = [(s, "slow", "blue"), (f, "fast", "acc")]
            if s == f:
                c.pointer(xs[s] - 20, y + 46, "slow", "green" if meet else "blue")
                c.pointer(xs[f] + 20, y + 46, "fast", "green" if meet else "acc")
            else:
                for i, lab, col in marks:
                    c.pointer(xs[i], y + 46, lab, col)
            say(c, x + 4 * 96 + 20, y + 60, note)
        return draw

    rows = [("Start", "Both pointers on the head.", row(0, 0, [("slow = fast = 3", "ink", 500)])),
            ("Step 1", "slow moves 1, fast moves 2.", row(1, 2, [("slow → 2, fast → 0", "ink", 500)])),
            ("Step 2", "fast goes −4, then follows the cycle back to 2.", row(2, 1, [("slow → 0, fast → 2", "ink", 500), ("fast is behind now", "mute", 500)])),
            ("Step 3", "fast catches up: both land on −4.", row(3, 3, [("slow == fast", "green", 700), ("✓ return True", "green", 700)], meet=True))]
    return {"walkthrough": partial(storyboard, title="3 → 2 → 0 → −4 → back to 2", rows=rows, row_h=136)}


# ---------------------------------------------------------------------------
@problem("linked-list/0143-reorder-list", "O(n)", "O(1)", "Middle, reverse, weave",
         "Three tools in a row: find the middle with slow/fast, reverse the second half in place, then weave the halves together.")
def reorder():
    def middle(c: Canvas, x, y, w, h):
        xs = c.nodes(x, y + 46, [1, 2, 3, 4], fills={1: "blue_soft", 3: "acc_soft"}, strokes={1: "blue", 3: "acc"})
        c.pointer(xs[1], y + 46, "slow", "blue")
        c.pointer(xs[3], y + 46, "fast", "acc")
        c.text(x, y + 122, "fast.next is None → slow sits at the end of the first half", size=14, fill="mute")

    def split(c: Canvas, x, y, w, h):
        c.text(x, y + 44, "first", size=13, fill="blue", weight=700, mono=True)
        c.nodes(x + 60, y + 22, [1, 2], fills={0: "blue_soft", 1: "blue_soft"}, strokes={0: "blue", 1: "blue"})
        c.text(x, y + 104, "second", size=13, fill="green", weight=700, mono=True)
        c.nodes(x + 60, y + 82, [4, 3], fills={0: "green_soft", 1: "green_soft"}, strokes={0: "green", 1: "green"})
        say(c, x + 360, y + 56, [("cut after slow,", "ink", 500), ("reverse 3 → 4 into 4 → 3", "green", 700)])

    def weave(c: Canvas, x, y, w, h):
        cols = ["blue", "green", "blue", "green"]
        c.nodes(x, y + 40, [1, 4, 2, 3], fills={i: col + "_soft" for i, col in enumerate(cols)},
                strokes={i: col for i, col in enumerate(cols)})
        c.text(x, y + 112, "Alternate: one from first, one from second.", size=14, fill="mute")

    rows = [("1. Middle", "slow moves 1, fast moves 2 (starting one ahead). slow stops on 2.", middle),
            ("2. Reverse", "Cut the list after slow and reverse the second half.", split, 140),
            ("3. Weave", "Merge alternately: 1, 4, 2, 3.", weave, 130)]
    return {"walkthrough": partial(storyboard, title="head = 1 → 2 → 3 → 4  ⇒  1 → 4 → 2 → 3", rows=rows, row_h=140)}


# ---------------------------------------------------------------------------
@problem("trees/0098-validate-binary-search-tree", "O(n)", "O(h)", "Pass down (low, high) bounds",
         "Every node must sit strictly between bounds inherited from all its ancestors, not just its parent. Narrow the bounds as you go down.")
def validate_bst():
    def tree_row(nodes, edges, bounds, bad, note):
        def draw(c: Canvas, x, y, w, h):
            pts = {k: (x + px, y + py, str(v)) for k, (v, px, py) in nodes.items()}
            fills = {k: ("acc_soft" if k == bad else "green_soft") for k in nodes}
            strokes = {k: ("acc" if k == bad else "green") for k in nodes}
            c.tree(pts, edges, fills=fills, strokes=strokes)
            for k, b in bounds.items():
                px, py, _ = pts[k]
                c.text(px + (46 if k == "a" else 0), py + (5 if k == "a" else 38), b, size=12, fill="acc" if k == bad else "mute", weight=600, anchor="middle", mono=True)
            say(c, x + 380, y + 60, note)
        return draw

    good = {"a": (2, 150, 34), "b": (1, 80, 110), "c": (3, 220, 110)}
    bad = {"a": (5, 150, 34), "b": (1, 70, 100), "c": (4, 230, 100), "d": (3, 180, 166), "e": (6, 280, 166)}
    rows = [("Valid", "Each child narrows one side: left gets (low, parent), right gets (parent, high).",
             tree_row(good, [("a", "b"), ("a", "c")], {"a": "(−∞, ∞)", "b": "(−∞, 2)", "c": "(2, ∞)"}, None,
                      [("every node inside its bounds", "ink", 500), ("✓ return True", "green", 700)]), 170),
            ("Invalid", "4 is a fine child of nothing in isolation, but it is in 5's right subtree, so it must be > 5.",
             tree_row(bad, [("a", "b"), ("a", "c"), ("c", "d"), ("c", "e")],
                      {"a": "(−∞, ∞)", "b": "(−∞, 5)", "c": "(5, ∞)", "d": "", "e": ""}, "c",
                      [("4 is not in (5, ∞)", "acc", 700), ("✗ return False", "acc", 700)]), 230)]
    return {"walkthrough": partial(storyboard, title="Checking each node against bounds from above", rows=rows)}


# ---------------------------------------------------------------------------
@problem("trees/0100-same-tree", "O(n)", "O(h)", "Compare node pairs recursively",
         "Two trees are the same if the roots match and the left subtrees are the same and the right subtrees are the same.")
def same_tree():
    def pair(p, q, bad, note):
        def draw(c: Canvas, x, y, w, h):
            for k, (nodes, edges, ox, name) in enumerate(((p[0], p[1], 0, "p"), (q[0], q[1], 190, "q"))):
                pts = {kk: (x + ox + px, y + py, str(v)) for kk, (v, px, py) in nodes.items()}
                ghost = [kk for kk, (v, _, _) in nodes.items() if v is None]
                for g in ghost:
                    px, py, _ = pts[g]
                    pts[g] = (px, py, "∅")
                fills = {kk: ("acc_soft" if kk in bad else "green_soft") for kk in nodes if kk not in ghost}
                strokes = {kk: ("acc" if kk in bad else "green") for kk in nodes if kk not in ghost}
                c.tree(pts, edges, fills=fills, strokes=strokes, ghost=ghost)
                c.text(x + ox + 80, y + 150, name, size=14, fill="mute", weight=700, anchor="middle", mono=True)
            say(c, x + 410, y + 60, note)
        return draw

    t123 = ({"r": (1, 80, 30), "l": (2, 30, 100), "x": (3, 130, 100)}, [("r", "l"), ("r", "x")])
    p2 = ({"r": (1, 80, 30), "l": (2, 30, 100), "x": (None, 130, 100)}, [("r", "l"), ("r", "x")])
    q2 = ({"r": (1, 80, 30), "l": (None, 30, 100), "x": (2, 130, 100)}, [("r", "l"), ("r", "x")])
    rows = [("Same", "Roots 1 = 1, left 2 = 2, right 3 = 3, and all the None children match too.",
             pair(t123, t123, [], [("every pair matches", "ink", 500), ("✓ True", "green", 700)])),
            ("Different", "Roots match, but p's left is 2 and q's left is None: one is None, the other isn't.",
             pair(p2, q2, ["l", "x"], [("2 vs None", "acc", 700), ("✗ False", "acc", 700)]))]
    return {"walkthrough": partial(storyboard, title="p and q, compared node by node", rows=rows, row_h=180)}


# ---------------------------------------------------------------------------
@problem("trees/0104-maximum-depth-of-binary-tree", "O(n)", "O(h)", "1 + max(left, right)",
         "The depth of a tree is 1 for the root plus the deeper of its two subtrees. An empty tree has depth 0.")
def max_depth():
    base = {3: (150, 30), 9: (70, 100), 20: (230, 100), 15: (180, 170), 7: (280, 170)}
    edges = [(3, 9), (3, 20), (20, 15), (20, 7)]
    ret = {9: 1, 15: 1, 7: 1, 20: 2, 3: 3}

    def row(show, note):
        def draw(c: Canvas, x, y, w, h):
            pts = {k: (x + px, y + py, str(k)) for k, (px, py) in base.items()}
            fills = {k: "green_soft" for k in show}
            strokes = {k: "green" for k in show}
            c.tree(pts, edges, fills=fills, strokes=strokes)
            for k in show:
                px, py, _ = pts[k]
                badge(c, px + 36, py - 16, f"→ {ret[k]}", "green")
            for d, py in ((1, 30), (2, 100), (3, 170)):
                c.text(x + 360, y + py + 5, f"depth {d}", size=13, fill="mute", mono=True)
            say(c, x + 460, y + 70, note)
        return draw

    rows = [("Leaves", "9, 15 and 7 have no children: 1 + max(0, 0) = 1.", row([9, 15, 7], [("leaves return 1", "green", 700)])),
            ("Bubble up", "20 returns 1 + max(1, 1) = 2, then the root returns 1 + max(1, 2) = 3.",
             row([9, 15, 7, 20, 3], [("root returns 3", "green", 700), ("= answer", "ink", 500)]))]
    return {"walkthrough": partial(storyboard, title="root = [3, 9, 20, null, null, 15, 7]", rows=rows, row_h=210)}


# ---------------------------------------------------------------------------
@problem("trees/0230-kth-smallest-element-in-a-bst", "O(n)", "O(n)", "Inorder walk = sorted order",
         "An inorder traversal (left, node, right) of a BST visits values in increasing order, so the kth visit is the answer.")
def kth_smallest():
    base = {3: (150, 30), 1: (70, 100), 4: (230, 100), 2: (120, 170)}
    edges = [(3, 1), (3, 4), (1, 2)]
    order = [1, 2, 3, 4]

    def walk(c: Canvas, x, y, w, h):
        pts = {k: (x + px, y + py, str(k)) for k, (px, py) in base.items()}
        c.tree(pts, edges, fills={k: "blue_soft" for k in base}, strokes={k: "blue" for k in base})
        for i, k in enumerate(order):
            px, py, _ = pts[k]
            badge(c, px - 34, py - 16, str(i + 1), "acc")
        say(c, x + 330, y + 70, [("orange badge = visit order", "mute", 500), ("left → node → right", "ink", 500)])

    def result(c: Canvas, x, y, w, h):
        c.array(x + 70, y + 30, order, cell=56, fills={0: "green_soft"}, strokes={0: "green"}, name="result")
        c.pointer(x + 70 + 28, y + 30, "k = 1", "green")
        say(c, x + 70 + 4 * 56 + 40, y + 50, [("sorted for free", "ink", 500), ("✓ result[k − 1] = 1", "green", 700)])

    rows = [("Inorder walk", "Go as far left as possible (1), then its right child 2, then 3, then 4.", walk, 210),
            ("Pick", "The list is sorted, so the kth smallest is result[k − 1].", result, 120)]
    return {"walkthrough": partial(storyboard, title="root = [3, 1, 4, null, 2], k = 1", rows=rows)}
