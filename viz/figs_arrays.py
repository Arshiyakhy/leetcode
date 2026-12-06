"""Figures: arrays & hashing, two pointers, sliding window, binary search."""

from functools import partial

from registry import problem
from svg import Canvas, storyboard, text_w


def chips(c: Canvas, x, y, title, items, hi=None, new=None, w=None):
    """A labelled box holding a row of value chips (a set or a small map)."""
    inner = sum(text_w(str(v), 14, mono=True) + 22 for v in items) + 16
    w = w or max(150, inner + 8)
    c.rect(x, y, w, 70, fill="bg", stroke="line", r=10)
    c.text(x + 12, y + 22, title, size=13, fill="mute", weight=600, mono=True)
    px = x + 10
    if not items:
        c.text(px + 2, y + 50, "{ } empty", size=14, fill="mute", mono=True)
    for v in items:
        s = str(v)
        cw = text_w(s, 14, mono=True) + 18
        fill = "green_soft" if v == hi else "blue_soft" if v == new else "cell"
        ink = "green" if v == hi else "blue" if v == new else "ink"
        c.rect(px, y + 32, cw, 28, fill=fill, r=6)
        c.text(px + cw / 2, y + 51, s, size=14, fill=ink, weight=700, anchor="middle", mono=True)
        px += cw + 6
    return w


def say(c: Canvas, x, y, lines):
    """Lines of (text, colour, weight) stacked 26px apart."""
    for k, (s, col, wt) in enumerate(lines):
        c.text(x, y + k * 26, s, size=15, fill=col, weight=wt)


# ---------------------------------------------------------------------------
@problem("arrays/0036-valid-sudoku", "O(1)", "O(1)", "One set per row, column and box",
         "Keep a set for every row, every column and every 3×3 box. A digit already in any of its three sets breaks the rules.",
         "The board is scanned row by row. The blue band is the current row and column, the outlined block is the current 3×3 box.")
def valid_sudoku():
    board = ["83..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1",
             "7...2...6", ".6....28.", "...419..5", "....8..79"]

    def state(tr, tc):
        rows, cols, sq = {}, {}, {}
        for r in range(9):
            for c in range(9):
                if (r, c) == (tr, tc):
                    return rows.get(r, []), cols.get(c, []), sq.get((r // 3, c // 3), [])
                v = board[r][c]
                if v != ".":
                    rows.setdefault(r, []).append(v)
                    cols.setdefault(c, []).append(v)
                    sq.setdefault((r // 3, c // 3), []).append(v)

    def row(tr, tc):
        def draw(c: Canvas, x, y, w, h):
            cell = 22
            gx, gy = x + 8, y + 20
            v = board[tr][tc]
            fills, strokes = {}, {}
            for k in range(9):
                fills[(tr, k)] = "blue_soft"
                fills[(k, tc)] = "blue_soft"
            fills[(tr, tc)], strokes[(tr, tc)] = "acc_soft", "acc"
            rs, cs, ss = state(tr, tc)
            dup = None
            br, bc = tr // 3 * 3, tc // 3 * 3
            for r in range(br, br + 3):
                for cc in range(bc, bc + 3):
                    if board[r][cc] == v and (r, cc) < (tr, tc):
                        dup = (r, cc)
            if dup:
                fills[dup], strokes[dup] = "acc_soft", "acc"
            c.grid(gx, gy, [[ch if ch != "." else "" for ch in r] for r in board], cell=cell, fills=fills,
                   strokes=strokes, size=12)
            for k in (3, 6):
                c.line(gx + k * cell, gy, gx + k * cell, gy + 9 * cell, stroke="mute", sw=2)
                c.line(gx, gy + k * cell, gx + 9 * cell, gy + k * cell, stroke="mute", sw=2)
            c.rect(gx + bc * cell, gy + br * cell, 3 * cell, 3 * cell, fill="none", stroke="acc", r=3, sw=2.5)
            sx = gx + 9 * cell + 36
            bad = v in ss
            c.rich(sx, y + 36, [("checking ", "mute", 500, False), (v, "acc", 700, True),
                                (f" at ({tr}, {tc})", "mute", 500, True)], size=15)
            chips(c, sx, y + 52, f"rows[{tr}]", rs, w=196)
            chips(c, sx + 206, y + 52, f"cols[{tc}]", cs, w=170)
            chips(c, sx, y + 132, f"squares[({tr // 3}, {tc // 3})]", ss, hi=v if bad else None, w=196)
            c.text(sx + 206, y + 160, "✗ 8 is already in this box" if bad else "✓ not in any set",
                   size=15, fill="acc" if bad else "green", weight=700)
            c.text(sx + 206, y + 186, "return False" if bad else "add it to all three", size=15,
                   fill="acc" if bad else "blue", weight=700)
        return draw

    rows = [("Cell (1, 4)", "9 is not in its row, column or box set yet, so it is added to all three.", row(1, 4)),
            ("Cell (2, 2)", "8 is already in the top-left box from cell (0, 0). Invalid board, stop.", row(2, 2))]
    return {"walkthrough": partial(storyboard, title="Scanning an invalid board (LeetCode example 2)", rows=rows, row_h=232)}


# ---------------------------------------------------------------------------
@problem("arrays/0049-group-anagrams", "O(n · m)", "O(n · m)", "Letter-count signature as key",
         "Anagrams have identical letter counts. Use the 26-slot count tuple as a hash map key and every anagram lands in the same bucket.")
def group_anagrams():
    letters = "abcdefghijklmnopqrstuvwxyz"

    def sig_row(word, note, col):
        def draw(c: Canvas, x, y, w, h):
            c.array(x, y + 34, list(word), cell=40, index=False)
            ax = x + len(word) * 40 + 14
            c.arrow(ax, y + 54, ax + 34, y + 54, stroke="mute")
            sx = ax + 46
            cnt = {ch: word.count(ch) for ch in word}
            for i, ch in enumerate(letters):
                on = ch in cnt
                c.rect(sx + i * 16, y + 38, 14, 32, fill=col + "_soft" if on else "cell", stroke=col if on else None, r=3, sw=1.5)
                if on:
                    c.text(sx + i * 16 + 7, y + 59, str(cnt[ch]), size=12, fill=col, weight=700, anchor="middle", mono=True)
                    c.text(sx + i * 16 + 7, y + 88, ch, size=12, fill=col, weight=700, anchor="middle", mono=True)
            c.text(sx, y + 112, note, size=14, fill=col, weight=700)
        return draw

    def result(c: Canvas, x, y, w, h):
        groups = [("a1 e1 t1", ["eat", "tea", "ate"], "blue"), ("a1 n1 t1", ["tan", "nat"], "green"), ("a1 b1 t1", ["bat"], "acc")]
        for k, (key, words, col) in enumerate(groups):
            gy = y + 26 + k * 40
            c.rect(x, gy, 150, 32, fill=col + "_soft", r=8)
            c.text(x + 75, gy + 21, key, size=14, fill=col, weight=700, anchor="middle", mono=True)
            c.arrow(x + 158, gy + 16, x + 196, gy + 16, stroke="mute")
            px = x + 206
            for wd in words:
                c.rect(px, gy, 62, 32, fill="cell", stroke="line", r=8)
                c.text(px + 31, gy + 21, wd, size=15, weight=700, anchor="middle", mono=True)
                px += 70

    rows = [("\"eat\"", "Count its letters: one a, one e, one t. That count tuple is a brand-new key.", sig_row("eat", "new key → new group [\"eat\"]", "blue")),
            ("\"tea\"", "Different order, same counts, so the exact same key.", sig_row("tea", "same key → joins [\"eat\", \"tea\"]", "blue")),
            ("\"tan\"", "n instead of e gives a different key, so a new group.", sig_row("tan", "new key → new group [\"tan\"]", "green")),
            ("Result", "After all six words the map's values are the answer.", result, 160)]
    return {"walkthrough": partial(storyboard, title='strs = ["eat", "tea", "tan", "ate", "nat", "bat"]', rows=rows, row_h=136)}


# ---------------------------------------------------------------------------
@problem("arrays/0128-longest-consecutive-sequence", "O(n)", "O(n)", "Only count from sequence starts",
         "Put everything in a set. Only start counting at a number whose num - 1 is missing; that makes every number counted once.")
def longest_consecutive():
    slots = [(1, 0), (2, 1), (3, 2), (4, 3), (100, 5), (200, 7)]   # value, slot position

    def row(start, streak, skip, verdict, col):
        def draw(c: Canvas, x, y, w, h):
            cell = 54
            by = y + 40
            for v, s in slots:
                px = x + s * cell
                fill, stroke = "cell", "line"
                if v in streak:
                    fill, stroke = col + "_soft", col
                if v == start:
                    fill, stroke = "acc_soft", "acc"
                if v == skip:
                    fill, stroke = "cell", "mute"
                c.rect(px + 2, by, cell - 4, 48, fill=fill, stroke=stroke, r=8, sw=2 if stroke != "line" else 1.2)
                c.text(px + cell / 2, by + 30, str(v), size=17, weight=700, anchor="middle", mono=True)
            for s in (4, 6):
                c.text(x + s * cell + cell / 2, by + 30, "…", size=17, fill="mute", anchor="middle")
            focus = start if start is not None else skip
            fx = x + dict(slots)[focus] * cell + cell / 2
            c.pointer(fx, by, "num", "acc")
            if streak and len(streak) > 1:
                xs = [x + dict(slots)[v] * cell for v in streak]
                c.span(0, by + 56, xs[0] + 4, xs[-1] + cell - 4, f"length {len(streak)}", col)
            say(c, x + 8 * cell + 10, by + 4, verdict)
        return draw

    rows = [("num = 100", "99 is not in the set, so 100 starts a sequence. 101 is missing too.",
             row(100, [100], None, [("99 missing → start", "ink", 500), ("length 1", "blue", 700)], "blue")),
            ("num = 4", "3 is in the set, so 4 is in the middle of a run. Skip it, its start will count it.",
             row(None, [], 4, [("3 exists → skip", "mute", 700)], "blue")),
            ("num = 1", "0 is missing, so 1 is a start. Walk up 2, 3, 4 until 5 is missing.",
             row(1, [1, 2, 3, 4], None, [("0 missing → start", "ink", 500), ("longest = 4", "green", 700)], "green"))]
    return {"walkthrough": partial(storyboard, title="nums = [100, 4, 200, 1, 3, 2] → set", rows=rows, row_h=132)}


# ---------------------------------------------------------------------------
@problem("arrays/0217-contains-duplicate", "O(n)", "O(n)", "Seen-it-before hash set",
         "Walk the array with a set. If the number is already in the set you found a duplicate; otherwise add it.")
def contains_duplicate():
    nums = [1, 2, 3, 1]

    def row(i):
        def draw(c: Canvas, x, y, w, h):
            seen = nums[:i]
            hit = nums[i] in seen
            fills, strokes = {i: "acc_soft"}, {i: "acc"}
            if hit:
                j = seen.index(nums[i])
                fills[j], strokes[j] = "green_soft", "green"
            c.array(x, y + 40, nums, cell=54, fills=fills, strokes=strokes)
            c.pointer(x + i * 54 + 27, y + 40, "n", "acc")
            say(c, x + 250, y + 52, [(f"is {nums[i]} in seen?", "ink", 500),
                                     ("✓ yes → return True" if hit else f"→ no, add {nums[i]}", "green" if hit else "blue", 700)])
            chips(c, x + w - 200, y + 24, "seen", seen + ([] if hit else [nums[i]]),
                  hi=nums[i] if hit else None, new=None if hit else nums[i], w=200)
        return draw

    caps = ["Empty set, 1 is new.", "2 is new, add it.", "3 is new, add it.", "1 is already in the set: duplicate found, stop early."]
    rows = [(f"n = {nums[i]}", caps[i], row(i)) for i in range(4)]
    return {"walkthrough": partial(storyboard, title="nums = [1, 2, 3, 1]", rows=rows, row_h=118)}


# ---------------------------------------------------------------------------
@problem("arrays/0238-product-of-array-except-self", "O(n)", "O(1) extra", "Prefix × suffix products",
         "Answer[i] = (product of everything left of i) × (product of everything right of i). Two passes, no division.")
def product_except_self():
    nums = [1, 2, 3, 4]

    def pass_row(name, vals, result, col, note):
        def draw(c: Canvas, x, y, w, h):
            ax = x + 80
            c.array(ax, y + 22, nums, cell=60, name="nums", index=False)
            c.array(ax, y + 88, vals, cell=60, name=name, index=False, fills={k: col + "_soft" for k in range(4)},
                    inks={k: col for k in range(4)})
            c.array(ax, y + 154, result, cell=60, name="result", fills={k: "green_soft" for k in range(4)} if name == "suffix" else None)
            say(c, ax + 4 * 60 + 30, y + 60, note)
        return draw

    rows = [("Pass 1 →", "Walk left to right. Before multiplying nums[i] in, store the running prefix into result[i].",
             pass_row("prefix", [1, 1, 2, 6], [1, 1, 2, 6], "blue",
                      [("prefix before i:", "mute", 500), ("1, 1, 1·2, 1·2·3", "blue", 700),
                       ("result = prefix", "ink", 500)])),
            ("Pass 2 ←", "Walk right to left with a running suffix and multiply it into result[i].",
             pass_row("suffix", [24, 12, 4, 1], [24, 12, 8, 6], "acc",
                      [("suffix after i:", "mute", 500), ("2·3·4, 3·4, 4, 1", "acc", 700),
                       ("result = prefix × suffix", "green", 700)]))]
    return {"walkthrough": partial(storyboard, title="nums = [1, 2, 3, 4] → [24, 12, 8, 6]", rows=rows, row_h=230)}


# ---------------------------------------------------------------------------
@problem("arrays/0242-valid-anagram", "O(n)", "O(1)", "Count up, count down",
         "Count every letter of s up and every letter of t down. They are anagrams only if every count ends at zero.")
def valid_anagram():
    def row(word, keys, counts, col, verdict, vcol):
        def draw(c: Canvas, x, y, w, h):
            c.array(x, y + 30, list(word), cell=40, index=False)
            cx = x + len(word) * 40 + 50
            c.arrow(cx - 40, y + 50, cx - 10, y + 50, stroke="mute")
            fills = {(1, k): ("green_soft" if v == 0 else col + "_soft") for k, v in enumerate(counts)}
            inks = {(1, k): ("green" if v == 0 else col) for k, v in enumerate(counts)}
            c.grid(cx, y + 18, [keys, [str(v) for v in counts]], cell=40, fills=fills, inks=inks, size=16)
            c.text(cx, y + 118, verdict, size=15, fill=vcol, weight=700)
        return draw

    rows = [("Count s", "s = \"anagram\": add 1 for each letter.",
             row("anagram", list("angrm"), [3, 1, 1, 1, 1], "blue", "counts after s", "blue")),
            ("Subtract t", "t = \"nagaram\": take 1 away for each letter. Everything returns to 0.",
             row("nagaram", list("angrm"), [0, 0, 0, 0, 0], "blue", "✓ all zero → True", "green")),
            ("Counter-example", "s = \"rat\", t = \"car\": t is left over at +1 and c at −1.",
             row("car", list("ratc"), [0, 0, 1, -1], "acc", "✗ not all zero → False", "acc"))]
    return {"walkthrough": partial(storyboard, title='s = "anagram", t = "nagaram"', rows=rows, row_h=136)}


# ---------------------------------------------------------------------------
@problem("arrays/0347-top-k-frequent-elements", "O(n)", "O(n)", "Bucket sort by frequency",
         "A count can be at most n, so make buckets 0..n indexed by frequency and read them from the top. No sorting needed.")
def top_k():
    def counts(c: Canvas, x, y, w, h):
        c.array(x, y + 30, [1, 1, 1, 2, 2, 3], cell=50)
        c.arrow(x + 320, y + 56, x + 360, y + 56, stroke="mute")
        c.hashmap(x + 372, y + 10, [(1, 3), (2, 2), (3, 1)], title="count  num → times", w=200)

    def buckets(hl):
        def draw(c: Canvas, x, y, w, h):
            items = ["", "3", "2", "1", "", "", ""]
            fills = {i: "cell" for i in range(7)}
            strokes = {}
            for i in hl:
                fills[i], strokes[i] = "green_soft", "green"
            c.array(x + 50, y + 34, items, cell=58, fills=fills, strokes=strokes, name="freq")
            c.text(x + 50 + 7 * 58 + 20, y + 50, "index = how often", size=14, fill="mute")
            c.text(x + 50 + 7 * 58 + 20, y + 72, "value = which numbers", size=14, fill="mute")
            if hl:
                c.arrow(x + 50 + 6 * 58 + 30, y + 120, x + 50 + 1 * 58 + 30, y + 120, stroke="green", sw=2.5)
                c.text(x + 50 + 7 * 58 + 20, y + 124, "res = [1, 2] → k reached", size=15, fill="green", weight=700)
        return draw

    rows = [("Count", "One pass builds number → how many times it appears.", counts, 118),
            ("Buckets", "Drop each number into the bucket at its count. Bucket 3 holds 1, bucket 2 holds 2.", buckets([])),
            ("Read high → low", "Walk from the top bucket down, collecting numbers until there are k of them.", buckets([3, 2]))]
    return {"walkthrough": partial(storyboard, title="nums = [1, 1, 1, 2, 2, 3], k = 2", rows=rows, row_h=140)}


# ---------------------------------------------------------------------------
@problem("binary-search/0704-binary-search", "O(log n)", "O(1)", "Halve the search range",
         "Look at the middle. If it is too small the answer can only be to the right, otherwise to the left. Each step throws away half.")
def binary_search():
    nums = [-1, 0, 3, 5, 9, 12]

    def row(lo, hi, note):
        def draw(c: Canvas, x, y, w, h):
            mid = lo + (hi - lo) // 2
            faded = [k for k in range(6) if k < lo or k > hi]
            fills = {mid: "acc_soft"}
            strokes = {mid: "acc"}
            if nums[mid] == 9:
                fills[mid], strokes[mid] = "green_soft", "green"
            c.array(x, y + 46, nums, cell=56, fills=fills, strokes=strokes, faded=faded)
            c.pointer(x + mid * 56 + 28, y + 46, "mid", "green" if nums[mid] == 9 else "acc")
            c.text(x + lo * 56 + 28, y + 136, "low", size=13, fill="blue", weight=700, anchor="middle", mono=True)
            c.text(x + hi * 56 + 28, y + 136 + (14 if lo == hi else 0), "high", size=13, fill="blue", weight=700, anchor="middle", mono=True)
            say(c, x + 6 * 56 + 30, y + 60, note)
        return draw

    rows = [("Step 1", "Range 0..5, mid = 2. nums[2] = 3 is less than 9, so drop the left half.",
             row(0, 5, [("nums[2] = 3 < 9", "ink", 500), ("→ low = mid + 1 = 3", "blue", 700)])),
            ("Step 2", "Range 3..5, mid = 4. nums[4] = 9, found.",
             row(3, 5, [("nums[4] = 9 == 9", "ink", 500), ("✓ return 4", "green", 700)]))]
    return {"walkthrough": partial(storyboard, title="nums = [-1, 0, 3, 5, 9, 12], target = 9", rows=rows, row_h=160)}


# ---------------------------------------------------------------------------
@problem("two-pointers/0011-container-with-most-water", "O(n)", "O(1)", "Move the shorter wall inward",
         "Start with the widest container. The shorter wall limits the area, so moving it is the only move that can ever help.")
def container():
    hs = [1, 8, 6, 2, 5, 4, 8, 3, 7]

    def row(l, r, note):
        def draw(c: Canvas, x, y, w, h):
            bw, gap = 34, 8
            water = min(hs[l], hs[r])
            top, ht = y + 22, 170
            k = (ht - 22) / max(hs)
            x1, x2 = x + l * (bw + gap) + bw / 2, x + r * (bw + gap) + bw / 2
            c.rect(x1, top + ht - water * k, x2 - x1, water * k, fill="blue_soft", r=0)
            c.bars(x, top, ht, hs, bw=bw, gap=gap, fills={l: "acc", r: "acc"})
            c.text(x1, top + ht + 34, "left", size=13, fill="acc", weight=700, anchor="middle", mono=True)
            c.text(x2, top + ht + 34, "right", size=13, fill="acc", weight=700, anchor="middle", mono=True)
            say(c, x + 9 * (bw + gap) + 24, y + 60, note)
        return draw

    rows = [("Start", "Widest possible: walls 0 and 8. The left wall (1) is shorter, so move it.",
             row(0, 8, [("min(1, 7) × 8 = 8", "ink", 500), ("best = 8", "blue", 700), ("move left (shorter)", "mute", 500)])),
            ("Best", "Walls 1 and 8: min(8, 7) × 7 = 49. The right wall is shorter now, so move right.",
             row(1, 8, [("min(8, 7) × 7 = 49", "ink", 500), ("best = 49", "green", 700), ("move right (shorter)", "mute", 500)]))]
    return {"walkthrough": partial(storyboard, title="height = [1, 8, 6, 2, 5, 4, 8, 3, 7]", rows=rows, row_h=240)}


# ---------------------------------------------------------------------------
@problem("two-pointers/0015-3sum", "O(n²)", "O(1) extra", "Sort, fix one, two pointers",
         "Sort first. Fix nums[i], then find pairs that sum to -nums[i] with left/right pointers. Skip equal values to avoid duplicates.")
def three_sum():
    nums = [-4, -1, -1, 0, 1, 2]

    def row(i, l, r, note, found=False, skip=False):
        def draw(c: Canvas, x, y, w, h):
            fills = {i: "acc_soft"}
            strokes = {i: "acc"}
            if l is not None:
                fills[l] = fills[r] = "green_soft" if found else "blue_soft"
                strokes[l] = strokes[r] = "green" if found else "blue"
            if skip:
                fills[i], strokes[i] = "cell", "mute"
            c.array(x, y + 44, nums, cell=56, fills=fills, strokes=strokes)
            c.pointer(x + i * 56 + 28, y + 44, "i", "mute" if skip else "acc")
            if l is not None:
                c.pointer(x + l * 56 + 28, y + 44 + 56 + 20, "left", "blue", up=False)
                c.pointer(x + r * 56 + 28, y + 44 + 56 + 20, "right", "blue", up=False)
            say(c, x + 6 * 56 + 30, y + 58, note)
        return draw

    rows = [("i = 0", "Fix −4: need a pair summing to 4. The biggest pair is 1 + 2 = 3, so nothing here.",
             row(0, 4, 5, [("−4 + 1 + 2 = −1 < 0", "ink", 500), ("left moves → never 0", "mute", 500)])),
            ("i = 1", "Fix −1: need 1. left = −1, right = 2 → sum 0. Record it, move both pointers.",
             row(1, 2, 5, [("−1 + −1 + 2 = 0", "ink", 500), ("✓ [−1, −1, 2]", "green", 700)], found=True)),
            ("i = 1", "Next pair: 0 and 1 → sum 0 again. Record it.",
             row(1, 3, 4, [("−1 + 0 + 1 = 0", "ink", 500), ("✓ [−1, 0, 1]", "green", 700)], found=True)),
            ("i = 2", "Same value as nums[1]. Every triplet it could make was already found, so skip.",
             row(2, None, None, [("nums[2] == nums[1]", "ink", 500), ("→ skip duplicate", "mute", 700)], skip=True))]
    return {"walkthrough": partial(storyboard, title="nums = [-1, 0, 1, 2, -1, -4] → sorted [-4, -1, -1, 0, 1, 2]", rows=rows, row_h=166)}


# ---------------------------------------------------------------------------
@problem("two-pointers/0125-valid-palindrome", "O(n)", "O(n)", "Clean, then compare ends",
         "Lowercase and keep only letters and digits. A palindrome reads the same reversed, so compare the cleaned list with its reverse.")
def palindrome():
    raw = "A man, a plan, a canal: Panama"
    clean = [ch for ch in raw.lower() if ch.isalnum()]

    def clean_row(c: Canvas, x, y, w, h):
        c.text(x, y + 36, f'"{raw}"', size=16, fill="mute", mono=True)
        c.arrow(x + 40, y + 48, x + 40, y + 70, stroke="mute")
        c.array(x, y + 78, clean, cell=29, index=False)

    def cmp_row(c: Canvas, x, y, w, h):
        g = {k: "green_soft" for k in range(len(clean))}
        c.array(x + 34, y + 26, clean, cell=29, index=False, fills=g, name="d")
        c.array(x + 34, y + 84, clean[::-1], cell=29, index=False, fills=g, name="rev")
        c.text(x + 34, y + 140, "✓ every position matches → True", size=15, fill="green", weight=700)

    rows = [("Clean", "Lowercase, then drop spaces, commas and the colon.", clean_row, 128),
            ("Compare", "d == d[::-1]: the cleaned list equals its reverse.", cmp_row, 160)]
    return {"walkthrough": partial(storyboard, title='s = "A man, a plan, a canal: Panama"', rows=rows)}


# ---------------------------------------------------------------------------
@problem("two-pointers/0167-two-sum-ii-input-array-is-sorted", "O(n)", "O(1)", "Squeeze from both ends",
         "In a sorted array, a sum that is too big can only shrink by moving right inward, and a sum too small can only grow by moving left.")
def two_sum_ii():
    nums = [2, 7, 11, 15]

    def row(l, r, note, found=False):
        def draw(c: Canvas, x, y, w, h):
            col = "green" if found else "acc"
            fills = {l: col + "_soft", r: col + "_soft"}
            strokes = {l: col, r: col}
            faded = [k for k in range(4) if k < l or k > r]
            c.array(x, y + 44, nums, cell=60, fills=fills, strokes=strokes, faded=faded)
            c.pointer(x + l * 60 + 30, y + 44, "left", col)
            c.pointer(x + r * 60 + 30, y + 44, "right", col)
            say(c, x + 4 * 60 + 40, y + 58, note)
        return draw

    rows = [("Step 1", "2 + 15 = 17 is too big. Only a smaller right value can help.",
             row(0, 3, [("2 + 15 = 17 > 9", "ink", 500), ("→ right −= 1", "acc", 700)])),
            ("Step 2", "2 + 11 = 13 is still too big. Move right again.",
             row(0, 2, [("2 + 11 = 13 > 9", "ink", 500), ("→ right −= 1", "acc", 700)])),
            ("Step 3", "2 + 7 = 9. Return 1-based indices.",
             row(0, 1, [("2 + 7 = 9", "ink", 500), ("✓ return [1, 2]", "green", 700)], found=True))]
    return {"walkthrough": partial(storyboard, title="numbers = [2, 7, 11, 15], target = 9", rows=rows, row_h=130)}


# ---------------------------------------------------------------------------
@problem("sliding-window/0003-longest-substring-without-repeating-characters", "O(n)", "O(min(n, Σ))",
         "Grow right, shrink left on repeat",
         "Keep a window with no repeats. Grow it with right; when the new character is already inside, shrink from the left until it isn't.")
def longest_substring():
    s = "abcabcbb"

    def window_at(rr):
        seen, left = set(), 0
        for right in range(rr + 1):
            removed = []
            while s[right] in seen:
                seen.remove(s[left])
                removed.append(left)
                left += 1
            seen.add(s[right])
        return left, removed

    def row(rr, note):
        def draw(c: Canvas, x, y, w, h):
            left, removed = window_at(rr)
            fills = {k: "blue_soft" for k in range(left, rr + 1)}
            strokes = {k: "blue" for k in range(left, rr + 1)}
            fills[rr], strokes[rr] = "acc_soft", "acc"
            c.array(x, y + 44, list(s), cell=50, fills=fills, strokes=strokes, faded=removed)
            c.pointer(x + left * 50 + 25 - (12 if left == rr else 0), y + 44, "left", "blue")
            c.pointer(x + rr * 50 + 25 + (12 if left == rr else 0), y + 44, "right", "acc")
            c.span(0, y + 120, x + left * 50 + 4, x + (rr + 1) * 50 - 4, f"window = {rr - left + 1}", "blue")
            say(c, x + 8 * 50 + 24, y + 58, note)
        return draw

    rows = [("right = 2", "a, b, c are all new. The window grows to \"abc\", length 3.",
             row(2, [("\"abc\"", "blue", 700), ("best = 3", "green", 700)])),
            ("right = 3", "Another a. It is already in the window, so drop s[0] and move left to 1.",
             row(3, [("a repeated → shrink", "acc", 700), ("\"bca\", best = 3", "ink", 500)])),
            ("right = 6", "b repeats. Shrink until the old b is gone: the window is just \"cb\".",
             row(6, [("b repeated → shrink", "acc", 700), ("\"cb\", best stays 3", "ink", 500)]))]
    return {"walkthrough": partial(storyboard, title='s = "abcabcbb" → 3', rows=rows, row_h=160)}


# ---------------------------------------------------------------------------
@problem("sliding-window/0121-best-time-to-buy-and-sell-stock", "O(n)", "O(1)", "Track the lowest price so far",
         "Walk the days once. Remember the cheapest price seen so far, and check what selling today would earn.")
def stock():
    prices = [7, 1, 5, 3, 6, 4]

    def row(day, low_day, note, best=False):
        def draw(c: Canvas, x, y, w, h):
            bw, gap = 44, 12
            top, ht = y + 20, 150
            fills = {low_day: "blue", day: "green" if best else "acc"}
            xs, k = c.bars(x, top, ht, prices, bw=bw, gap=gap, fills=fills)
            ly = top + ht - prices[low_day] * k
            c.line(xs[low_day] - bw / 2, ly, xs[-1] + bw / 2 + 10, ly, stroke="blue", sw=1.5, dash=True)
            c.text(xs[-1] + bw / 2 + 14, ly + 5, "lowest", size=13, fill="blue", weight=700)
            if best:
                c.arrow(xs[day] + bw / 2 + 6, ly, xs[day] + bw / 2 + 6, top + ht - prices[day] * k, stroke="green", sw=2.5)
            say(c, x + 6 * (bw + gap) + 80, y + 60, note)
        return draw

    rows = [("Day 1", "Price 1 is a new low. Selling today earns nothing, but it's the best day to have bought.",
             row(1, 1, [("1 < 7 → lowest = 1", "blue", 700), ("profit 0", "mute", 500)])),
            ("Day 4", "Selling at 6 after buying at 1 earns 5, the best so far and the final answer.",
             row(4, 1, [("6 − 1 = 5", "ink", 500), ("✓ max_profit = 5", "green", 700)], best=True))]
    return {"walkthrough": partial(storyboard, title="prices = [7, 1, 5, 3, 6, 4]", rows=rows, row_h=210)}
