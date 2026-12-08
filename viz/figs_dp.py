"""Figures: dynamic programming."""

from functools import partial

from registry import problem
from svg import Canvas, storyboard


def say(c: Canvas, x, y, lines):
    for k, (s, col, wt) in enumerate(lines):
        c.text(x, y + k * 26, s, size=15, fill=col, weight=wt)


def hop(c: Canvas, x0, cell, y, i, j, col="blue", lift=26):
    """Curved arrow above an array, from cell i to cell j."""
    c.arrow(x0 + i * cell + cell / 2, y - 4, x0 + j * cell + cell / 2 - 3, y - 4, stroke=col, sw=2,
            curve=-min(lift + abs(i - j) * 6, 60) if j > i else min(lift + abs(i - j) * 6, 60))


# ---------------------------------------------------------------------------
@problem("dp/0053-maximum-subarray", "O(n)", "O(1)", "Kadane: drop a negative prefix",
         "Track the best sum of a subarray ending here. If that running sum goes negative it can only hurt, so restart from the current number.")
def max_subarray():
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    cur, best, run, b = [], [], 0, nums[0]
    for n in nums:
        run = 0 if run < 0 else run
        run += n
        b = max(b, run)
        cur.append(run)
        best.append(b)

    def row(upto, hl, note, span=False):
        def draw(c: Canvas, x, y, w, h):
            ax, cell = x + 66, 52
            fills = {i: "acc_soft" for i in hl}
            strokes = {i: "acc" for i in hl}
            if span:
                fills = {i: "green_soft" for i in range(3, 7)}
                strokes = {i: "green" for i in range(3, 7)}
            c.array(ax, y + 20, nums, cell=cell, fills=fills, strokes=strokes, name="nums")
            c.array(ax, y + 100, [str(v) if i <= upto else "" for i, v in enumerate(cur)], cell=cell, index=False,
                    name="curSum", inks={i: "blue" for i in range(9)}, fills={i: "acc_soft" for i in hl})
            c.array(ax, y + 160, [str(v) if i <= upto else "" for i, v in enumerate(best)], cell=cell, index=False,
                    name="maxSub", inks={i: "green" for i in range(9)})
            if span:
                c.span(0, y + 220, ax + 3 * cell + 4, ax + 7 * cell - 4, "4 − 1 + 2 + 1 = 6", "green")
            else:
                say(c, ax, y + 244, note)
        return draw

    rows = [("Reset at 4", "Before 4 the running sum is −2. Carrying it would only lower the total, so start fresh: curSum = 4.",
             row(3, [3], [("curSum < 0 → reset to 0, then add 4", "acc", 700)])),
            ("Answer", "The running sum peaks at 6 on index 6. maxSub remembers it even after −5 drags curSum down.",
             row(8, [], [], span=True))]
    return {"walkthrough": partial(storyboard, title="nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]", rows=rows, row_h=272)}


# ---------------------------------------------------------------------------
@problem("dp/0062-unique-paths", "O(m · n)", "O(m · n)", "Grid DP: up + left",
         "You can only arrive from above or from the left, so paths(r, c) = paths(r − 1, c) + paths(r, c − 1). Edges have exactly 1 path.")
def unique_paths():
    full = [[1] * 7, [1, 2, 3, 4, 5, 6, 7], [1, 3, 6, 10, 15, 21, 28]]

    def row(upto, target, note):
        def draw(c: Canvas, x, y, w, h):
            cell = 46
            rows = [[str(v) if (r == 0 or cc == 0 or (r, cc) <= upto) else "" for cc, v in enumerate(full[r])] for r in range(3)]
            fills = {(0, k): "blue_soft" for k in range(7)} | {(k, 0): "blue_soft" for k in range(3)}
            strokes = {}
            if target:
                tr, tc = target
                fills[target], strokes[target] = "acc_soft", "acc"
                fills[(tr - 1, tc)] = fills[(tr, tc - 1)] = "green_soft"
            if upto == (2, 6):
                fills[(2, 6)], strokes[(2, 6)] = "green_soft", "green"
            c.grid(x, y + 22, rows, cell=cell, fills=fills, strokes=strokes, size=15)
            if target:
                tr, tc = target
                cx, cy = x + tc * cell + cell / 2, y + 22 + tr * cell + cell / 2
                c.arrow(cx, cy - cell + 14, cx, cy - 14, stroke="green", sw=2, head=7)
                c.arrow(cx - cell + 14, cy, cx - 14, cy, stroke="green", sw=2, head=7)
            say(c, x + 7 * cell + 30, y + 52, note)
        return draw

    rows = [("Edges", "Along the top row and left column there is only one way: straight across or straight down.",
             row((0, 0), None, [("first row and column = 1", "blue", 700)])),
            ("Fill", "Each cell adds the cell above and the cell to its left: dp[2][2] = 3 + 3 = 6.",
             row((2, 2), (2, 2), [("dp[2][2] = 3 + 3 = 6", "ink", 500), ("from above + from left", "green", 700)])),
            ("Answer", "The bottom-right cell holds the total number of paths.",
             row((2, 6), None, [("dp[2][6] = 28", "green", 700)]))]
    return {"walkthrough": partial(storyboard, title="m = 3, n = 7 → 28", rows=rows, row_h=180)}


# ---------------------------------------------------------------------------
@problem("dp/0070-climbing-stairs", "O(n)", "O(n)", "Fibonacci-style DP",
         "To reach step i your last move was 1 step (from i − 1) or 2 steps (from i − 2), so ways(i) = ways(i − 1) + ways(i − 2).")
def climbing():
    dp = [1, 1, 2, 3, 5, 8]

    def row(i, note):
        def draw(c: Canvas, x, y, w, h):
            cell = 60
            ax = x + 40
            vals = [str(v) if k <= i else "" for k, v in enumerate(dp)]
            fills = {i: "acc_soft", i - 1: "blue_soft", i - 2: "blue_soft"} if i >= 2 else {0: "blue_soft", 1: "blue_soft"}
            strokes = {i: "acc"} if i >= 2 else {}
            if i == 5:
                fills[5], strokes[5] = "green_soft", "green"
            c.array(ax, y + 64, vals, cell=cell, fills=fills, strokes=strokes, name="dp")
            if i >= 2:
                hop(c, ax, cell, y + 64, i - 1, i, "blue", 22)
                hop(c, ax, cell, y + 64, i - 2, i, "blue", 34)
            say(c, ax + 6 * cell + 30, y + 80, note)
        return draw

    rows = [("Base", "One way to stand at step 0, one way to reach step 1.", row(1, [("dp[0] = dp[1] = 1", "blue", 700)])),
            ("Step 4", "Arrive with a 1-step from 3 or a 2-step from 2: 3 + 2 = 5.", row(4, [("dp[4] = dp[3] + dp[2]", "ink", 500), ("= 3 + 2 = 5", "acc", 700)])),
            ("Answer", "dp[5] = 5 + 3 = 8 ways to climb 5 steps.", row(5, [("dp[5] = 8", "green", 700)]))]
    return {"walkthrough": partial(storyboard, title="n = 5", rows=rows, row_h=150)}


# ---------------------------------------------------------------------------
@problem("dp/0139-word-break", "O(n · m · L)", "O(n)", "Prefix DP with memo",
         "f(i) asks: can the first i letters be split into words? It's true if some word ends at i and f(i − len(word)) is true.")
def word_break():
    s = "leetcode"

    def row(i, word, note, done=False):
        def draw(c: Canvas, x, y, w, h):
            cell = 50
            fills = {k: "cell" for k in range(8)}
            strokes = {}
            if word:
                a = i - len(word)
                for k in range(a, i):
                    fills[k], strokes[k] = "green_soft", "green"
            if done:
                for k in range(8):
                    fills[k], strokes[k] = ("blue_soft", "blue") if k < 4 else ("green_soft", "green")
            c.array(x, y + 36, list(s), cell=cell, index=False, fills=fills, strokes=strokes,
                    faded=[k for k in range(8) if k >= i])
            for k in range(9):
                c.text(x + k * cell, y + 106, str(k), size=12, fill="acc" if k in (i, i - len(word or "")) and word else "mute",
                       weight=700 if word and k in (i, i - len(word)) else 400, anchor="middle", mono=True)
            if word:
                c.span(0, y + 114, x + (i - len(word)) * cell + 4, x + i * cell - 4, f'"{word}"', "green")
            say(c, x + 8 * cell + 30, y + 52, note)
        return draw

    rows = [("f(8)", 's[:8] ends with "code". Then the rest, the first 4 letters, must work: ask f(4).',
             row(8, "code", [('ends with "code"', "green", 700), ("→ f(8 − 4) = f(4)?", "ink", 500)])),
            ("f(4)", 's[:4] = "leet" ends with "leet", which leaves f(0).',
             row(4, "leet", [('ends with "leet"', "green", 700), ("→ f(0) = True", "ink", 500)])),
            ("Answer", "f(0) is the empty prefix: trivially True. So f(4) and f(8) are True.",
             row(8, None, [("leet | code", "ink", 700), ("✓ True", "green", 700)], done=True))]
    return {"walkthrough": partial(storyboard, title='s = "leetcode", wordDict = ["leet", "code"]', rows=rows, row_h=160)}


# ---------------------------------------------------------------------------
@problem("dp/0198-house-robber", "O(n)", "O(n)", "Take / skip DP",
         "f(i) = best total if house i is the last one robbed: nums[i] + the better of f(i − 2) and f(i − 3).")
def house_robber():
    nums = [2, 7, 9, 3, 1]
    f = [2, 7, 11, 10, 12]

    def row(i, note, final=False):
        def draw(c: Canvas, x, y, w, h):
            cell = 62
            ax = x + 50
            fills, strokes = {}, {}
            if not final:
                fills[i], strokes[i] = "acc_soft", "acc"
                for j in (i - 2, i - 3):
                    if j >= 0:
                        fills[j] = "blue_soft"
            c.array(ax, y + 50, nums, cell=cell, name="nums", fills=fills, strokes=strokes)
            fv = [str(v) if k <= (4 if final else i) else "" for k, v in enumerate(f)]
            ff = {3: "green_soft", 4: "green_soft"} if final else {i: "acc_soft"}
            fs = {4: "green"} if final else {}
            c.array(ax, y + 120, fv, cell=cell, name="f", index=False, fills=ff, strokes=fs,
                    inks={k: "blue" for k in range(5)})
            if not final:
                for j, lift in ((i - 2, 22), (i - 3, 34)):
                    if j >= 0:
                        hop(c, ax, cell, y + 50, j, i, "blue", lift)
            say(c, ax + 5 * cell + 30, y + 70, note)
        return draw

    rows = [("i = 2", "Rob house 2 (9). The house before must be 0 or −1 (none): 9 + max(2, 0) = 11.",
             row(2, [("f(2) = 9 + max(f(0), f(−1))", "ink", 500), ("= 9 + 2 = 11", "acc", 700)])),
            ("i = 4", "Rob house 4 (1). Best previous end is house 2: 1 + max(11, 7) = 12.",
             row(4, [("f(4) = 1 + max(f(2), f(1))", "ink", 500), ("= 1 + 11 = 12", "acc", 700)])),
            ("Answer", "The last robbed house is either the last or second-to-last.",
             row(4, [("max(f(4), f(3))", "ink", 500), ("= max(12, 10) = 12", "green", 700)], final=True))]
    return {"walkthrough": partial(storyboard, title="nums = [2, 7, 9, 3, 1] → 12 (rob 2 + 9 + 1)", rows=rows, row_h=180)}


# ---------------------------------------------------------------------------
@problem("dp/0300-longest-increasing-subsequence", "O(n²)", "O(n)", "LIS starting at i, from the right",
         "LIS[i] = the longest increasing run that starts at i. Fill from the right: 1 + the best LIS[j] for any later, bigger nums[j].")
def lis():
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    L = [2, 2, 4, 3, 3, 2, 1, 1]

    def row(i, cands, note, final=False):
        def draw(c: Canvas, x, y, w, h):
            cell = 54
            ax = x + 52
            fills, strokes = {}, {}
            if final:
                for k in (2, 3, 5, 7):
                    fills[k], strokes[k] = "green_soft", "green"
            else:
                fills[i], strokes[i] = "acc_soft", "acc"
                for j in cands:
                    fills[j] = "blue_soft"
            c.array(ax, y + 52, nums, cell=cell, name="nums", fills=fills, strokes=strokes)
            lv = [str(v) if (final or k >= i) else "" for k, v in enumerate(L)]
            lf = {2: "green_soft"} if final else {i: "acc_soft"}
            c.array(ax, y + 134, lv, cell=cell, name="LIS", index=False, fills=lf, inks={k: "blue" for k in range(8)})
            if not final:
                best = max(cands, key=lambda j: L[j])
                hop(c, ax, cell, y + 52, i, best, "blue", 24)
            say(c, ax, y + 212, note)
        return draw

    rows = [("i = 5", "nums[5] = 7. Later and bigger: 101 and 18, each with LIS 1. So LIS[5] = 2.",
             row(5, [6, 7], [("LIS[5] = 1 + max(1, 1) = 2", "ink", 500)])),
            ("i = 2", "nums[2] = 2 is smaller than everything after it. Best follower is 5 or 3 (LIS 3), so 4.",
             row(2, [3, 4, 5, 6, 7], [("LIS[2] = 1 + 3 = 4", "acc", 700)])),
            ("Answer", "max(LIS) = 4, for example 2 → 5 → 7 → 18.",
             row(0, [], [("max(LIS) = 4", "green", 700)], final=True))]
    return {"walkthrough": partial(storyboard, title="nums = [10, 9, 2, 5, 3, 7, 101, 18]", rows=rows, row_h=232)}


# ---------------------------------------------------------------------------
@problem("dp/0322-coin-change", "O(amount · coins)", "O(amount)", "Min over the last coin",
         "f(a) = fewest coins for amount a. Try each coin as the last one: 1 + f(a − coin), keep the minimum. Memo stops repeated work.")
def coin_change():
    memo = [0, 1, 1, 2, 2, 1, 2, 2, 3, 3, 2, 3]

    def row(a, note):
        def draw(c: Canvas, x, y, w, h):
            cell = 46
            ax = x + 40
            vals = [str(v) if k <= a else "" for k, v in enumerate(memo)]
            fills, strokes = {a: "acc_soft"}, {a: "acc"}
            best = min((memo[a - coin], coin) for coin in (1, 2, 5) if a - coin >= 0)
            for coin in (1, 2, 5):
                if a - coin >= 0:
                    fills[a - coin] = "green_soft" if (memo[a - coin], coin) == best else "blue_soft"
            c.array(ax, y + 78, vals, cell=cell, name="f", fills=fills, strokes=strokes)
            for coin, lift in ((1, 18), (2, 30), (5, 30)):
                if a - coin >= 0:
                    hop(c, ax, cell, y + 78, a - coin, a, "green" if (memo[a - coin], coin) == best else "blue", lift)
                    c.text(ax + (a - coin) * cell + cell / 2, y + 160, f"−{coin}", size=12, fill="mute", anchor="middle", mono=True)
            say(c, ax, y + 190, note)
        return draw

    rows = [("f(5)", "Coin 5 lands exactly on f(0) = 0, so one coin beats 4 → 2 → … paths.",
             row(5, [("f(5) = 1 + min(f(4), f(3), f(0)) = 1 + 0 = 1", "ink", 500)])),
            ("f(11)", "Try 1, 2 and 5 as the last coin: f(10) = 2, f(9) = 3, f(6) = 2. Best is 2, plus this coin.",
             row(11, [("f(11) = 1 + min(2, 3, 2) = 3", "green", 700), ("e.g. 5 + 5 + 1", "mute", 500)]))]
    return {"walkthrough": partial(storyboard, title="coins = [1, 2, 5], amount = 11", rows=rows, row_h=230)}


# ---------------------------------------------------------------------------
@problem("dp/1143-longest-common-subsequence", "O(m · n)", "O(m · n)", "Match: diagonal + 1, else max(up, left)",
         "dp[i][j] = LCS of text1[:i] and text2[:j]. If the last characters match, extend the diagonal by 1; otherwise drop one of them and keep the better of up and left.")
def lcs():
    t1, t2 = "abcde", "ace"
    full = [[0] * 4 for _ in range(6)]
    for i in range(1, 6):
        for j in range(1, 4):
            full[i][j] = full[i - 1][j - 1] + 1 if t1[i - 1] == t2[j - 1] else max(full[i - 1][j], full[i][j - 1])

    def row(upto, target, kind, note):
        def draw(c: Canvas, x, y, w, h):
            cell, gx, gy = 40, x + 30, y + 44
            rows = [[str(full[r][k]) if (r, k) <= upto or r == 0 or k == 0 else "" for k in range(4)] for r in range(6)]
            fills = {(0, k): "blue_soft" for k in range(4)} | {(r, 0): "blue_soft" for r in range(6)}
            strokes = {}
            if target:
                tr, tc = target
                fills[target], strokes[target] = "acc_soft", "acc"
                src = [(tr - 1, tc - 1)] if kind == "match" else [(tr - 1, tc), (tr, tc - 1)]
                for s in src:
                    fills[s] = "green_soft"
            if upto == (5, 3) and not target:
                fills[(5, 3)], strokes[(5, 3)] = "green_soft", "green"
            c.grid(gx, gy, rows, cell=cell, fills=fills, strokes=strokes, size=15)
            for k, ch in enumerate('"' + t2):
                c.text(gx + k * cell + cell / 2, gy - 10, '""' if k == 0 else ch, size=13, fill="mute", anchor="middle", mono=True)
            for r, ch in enumerate('"' + t1):
                c.text(gx - 10, gy + r * cell + cell / 2 + 5, '""' if r == 0 else ch, size=13, fill="mute", anchor="end", mono=True)
            if target:
                tr, tc = target
                cx, cy = gx + tc * cell + cell / 2, gy + tr * cell + cell / 2
                if kind == "match":
                    c.arrow(cx - cell + 12, cy - cell + 12, cx - 12, cy - 12, stroke="green", sw=2, head=7)
                else:
                    c.arrow(cx, cy - cell + 12, cx, cy - 13, stroke="green", sw=2, head=7)
                    c.arrow(cx - cell + 12, cy, cx - 13, cy, stroke="green", sw=2, head=7)
            say(c, gx + 4 * cell + 40, gy + 30, note)
        return draw

    rows = [("Match", "text1[2] = 'c' equals text2[1] = 'c', so take the diagonal (LCS without both c's) and add 1.",
             row((3, 2), (3, 2), "match", [("'c' == 'c'", "acc", 700), ("dp[3][2] = dp[2][1] + 1 = 2", "ink", 500)])),
            ("Mismatch", "'d' vs 'e' differ: one of them isn't in the LCS, so keep the better of dropping either.",
             row((4, 3), (4, 3), "skip", [("'d' != 'e'", "acc", 700), ("dp[4][3] = max(up, left) = 2", "ink", 500)])),
            ("Answer", "The bottom-right cell covers both full strings: the LCS is \"ace\".",
             row((5, 3), None, None, [("dp[5][3] = 3", "green", 700), ('LCS = "ace"', "mute", 500)]))]
    return {"walkthrough": partial(storyboard, title='text1 = "abcde", text2 = "ace" → 3', rows=rows, row_h=300)}


# ---------------------------------------------------------------------------
@problem("dp/0072-edit-distance", "O(m · n)", "O(m · n)", "Match: diagonal, else 1 + min(up, left, diagonal)",
         "dp[i][j] = edits to turn word1[:i] into word2[:j]. Same last letter: copy the diagonal. Different: 1 + the cheapest of delete (up), insert (left) and replace (diagonal).")
def edit_distance():
    w1, w2 = "horse", "ros"
    R, C = len(w1) + 1, len(w2) + 1
    full = [[0] * C for _ in range(R)]
    for i in range(R):
        for j in range(C):
            if i == 0 or j == 0:
                full[i][j] = i + j
            elif w1[i - 1] == w2[j - 1]:
                full[i][j] = full[i - 1][j - 1]
            else:
                full[i][j] = 1 + min(full[i - 1][j], full[i][j - 1], full[i - 1][j - 1])

    def row(upto, target, kind, note):
        def draw(c: Canvas, x, y, w, h):
            cell, gx, gy = 40, x + 30, y + 44
            rows = [[str(full[r][k]) if r == 0 or k == 0 or (upto and (r, k) <= upto) else "" for k in range(C)] for r in range(R)]
            fills = {(0, k): "blue_soft" for k in range(C)} | {(r, 0): "blue_soft" for r in range(R)}
            strokes = {}
            if target:
                tr, tc = target
                fills[target], strokes[target] = "acc_soft", "acc"
                src = [(tr - 1, tc - 1)] if kind == "match" else [(tr - 1, tc), (tr, tc - 1), (tr - 1, tc - 1)]
                for s in src:
                    fills[s] = "green_soft"
            if upto == (R - 1, C - 1) and not target:
                fills[upto], strokes[upto] = "green_soft", "green"
            c.grid(gx, gy, rows, cell=cell, fills=fills, strokes=strokes, size=15)
            for k, ch in enumerate('"' + w2):
                c.text(gx + k * cell + cell / 2, gy - 10, '""' if k == 0 else ch, size=13, fill="mute", anchor="middle", mono=True)
            for r, ch in enumerate('"' + w1):
                c.text(gx - 10, gy + r * cell + cell / 2 + 5, '""' if r == 0 else ch, size=13, fill="mute", anchor="end", mono=True)
            if target:
                tr, tc = target
                cx, cy = gx + tc * cell + cell / 2, gy + tr * cell + cell / 2
                c.arrow(cx - cell + 12, cy - cell + 12, cx - 12, cy - 12, stroke="green", sw=2, head=7)
                if kind != "match":
                    c.arrow(cx, cy - cell + 12, cx, cy - 13, stroke="green", sw=2, head=7)
                    c.arrow(cx - cell + 12, cy, cx - 13, cy, stroke="green", sw=2, head=7)
            say(c, gx + C * cell + 40, gy + 30, note)
        return draw

    rows = [("Edges", "Turning a prefix into the empty string (or back) takes one delete or insert per letter, so the edges count up.",
             row(None, None, None, [("dp[i][0] = i,  dp[0][j] = j", "ink", 700), ("only deletes or inserts", "mute", 500)])),
            ("Match", "word1 'o' equals word2 'o': no edit needed, so copy the diagonal.",
             row((2, 2), (2, 2), "match", [("'o' == 'o'", "acc", 700), ("dp[2][2] = dp[1][1] = 1", "ink", 500)])),
            ("Mismatch", "'s' vs 'o' differ: pay one edit plus the cheapest of delete (up), insert (left) or replace (diagonal).",
             row((4, 2), (4, 2), "skip", [("'s' != 'o'", "acc", 700), ("1 + min(2, 3, 2) = 3", "ink", 500)])),
            ("Answer", "The bottom-right cell covers both full words: 3 edits.",
             row((R - 1, C - 1), None, None, [("dp[5][3] = 3", "green", 700), ("horse → rorse → rose → ros", "mute", 500)]))]
    return {"walkthrough": partial(storyboard, title='word1 = "horse", word2 = "ros" → 3', rows=rows, row_h=300)}


# ---------------------------------------------------------------------------
@problem("dp/0518-coin-change-ii", "O(n · amount)", "O(n · amount)", "Unbounded knapsack: up + left by coin",
         "dp[i][a] = ways to make amount a with the first i coins. Either never use coin i (the cell above) or use it at least once (the same row, coin to the left). Add the two.")
def coin_change_ii():
    amount, coins = 5, [1, 2, 5]
    R, C = len(coins) + 1, amount + 1
    full = [[0] * C for _ in range(R)]
    for r in range(R):
        full[r][0] = 1
    for r in range(1, R):
        for a in range(1, C):
            full[r][a] = full[r - 1][a] + (full[r][a - coins[r - 1]] if a >= coins[r - 1] else 0)

    def row(upto, target, kind, note):
        def draw(c: Canvas, x, y, w, h):
            cell, gx, gy = 40, x + 46, y + 44
            rows = [[str(full[r][k]) if r == 0 or k == 0 or (upto and (r, k) <= upto) else "" for k in range(C)] for r in range(R)]
            fills = {(0, k): "blue_soft" for k in range(C)} | {(r, 0): "blue_soft" for r in range(R)}
            strokes = {}
            if target:
                tr, tc = target
                fills[target], strokes[target] = "acc_soft", "acc"
                fills[(tr - 1, tc)] = "green_soft"
                if kind == "use":
                    fills[(tr, tc - coins[tr - 1])] = "green_soft"
            if upto == (R - 1, C - 1) and not target:
                fills[upto], strokes[upto] = "green_soft", "green"
            c.grid(gx, gy, rows, cell=cell, fills=fills, strokes=strokes, size=15)
            for k in range(C):
                c.text(gx + k * cell + cell / 2, gy - 10, str(k), size=13, fill="mute", anchor="middle", mono=True)
            for r, lab in enumerate(["none"] + [f"+{v}" for v in coins]):
                c.text(gx - 10, gy + r * cell + cell / 2 + 5, lab, size=13, fill="mute", anchor="end", mono=True)
            if target:
                tr, tc = target
                cx, cy = gx + tc * cell + cell / 2, gy + tr * cell + cell / 2
                c.arrow(cx, cy - cell + 12, cx, cy - 13, stroke="green", sw=2, head=7)
                if kind == "use":
                    sx = gx + (tc - coins[tr - 1]) * cell + cell / 2
                    c.arrow(sx + 4, cy + 14, cx - 4, cy + 14, stroke="green", sw=2, head=6)
            say(c, gx + C * cell + 40, gy + 30, note)
        return draw

    rows = [("Edges", "Amount 0 has exactly one way (take nothing). With no coins, every other amount has none.",
             row(None, None, None, [("dp[i][0] = 1", "ink", 700), ("dp[0][a] = 0 for a > 0", "mute", 500)])),
            ("Use the coin", "Coin 2 fits in amount 4: ways without it (above) plus ways that use it at least once (2 cells left, same row).",
             row((2, 4), (2, 4), "use", [("coin 2 ≤ 4", "acc", 700), ("dp[2][4] = 1 + 2 = 3", "ink", 500)])),
            ("Too big", "Coin 5 doesn't fit in amount 3, so the only ways are the ones without it: copy the cell above.",
             row((3, 3), (3, 3), "skip", [("coin 5 > 3", "acc", 700), ("dp[3][3] = dp[2][3] = 2", "ink", 500)])),
            ("Answer", "The bottom-right cell uses every coin for the full amount.",
             row((R - 1, C - 1), None, None, [("dp[3][5] = 4", "green", 700), ("5 · 2+2+1 · 2+1+1+1 · 1×5", "mute", 500)]))]
    return {"walkthrough": partial(storyboard, title="amount = 5, coins = [1, 2, 5] → 4", rows=rows, row_h=260)}
