"""Tiny SVG drawing kit for the problem READMEs.

Every figure is drawn twice, once per GitHub theme, and shown with
<picture><source media="(prefers-color-scheme: dark)">, which GitHub
switches with the viewer's GitHub theme.
"""

from dataclasses import dataclass
from math import atan2, cos, sin, hypot

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"


@dataclass(frozen=True)
class Theme:
    name: str
    bg: str
    ink: str
    mute: str
    line: str
    cell: str
    acc: str       # vermilion: the thing being looked at right now
    acc_soft: str
    blue: str      # second pointer / left side
    blue_soft: str
    green: str     # found / done / right side
    green_soft: str
    on_acc: str


LIGHT = Theme("light", "#ffffff", "#1f2328", "#59636e", "#d0d7de", "#f6f8fa",
              "#e0431a", "#ffe6dd", "#0969da", "#ddf4ff", "#1a7f37", "#dafbe1", "#ffffff")
DARK = Theme("dark", "#0d1117", "#e6edf3", "#9198a1", "#30363d", "#161b22",
             "#ff6a3d", "#3a1a10", "#4493f8", "#0c2d6b", "#3fb950", "#0f2e1a", "#0d1117")
THEMES = (LIGHT, DARK)

DIFF = {"Easy": "green", "Medium": "#d4a72c", "Hard": "#cf222e"}


def esc(s) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def text_w(s: str, size: float, mono=False, bold=False) -> float:
    """Rough width estimate, good enough for layout and wrapping."""
    if mono:
        return len(s) * size * 0.61
    k = 0.56 if bold else 0.53
    return sum(size * (0.3 if c in " .,:;'|il!" else 0.62 if c.isupper() else k) for c in s)


def wrap(s: str, size: float, width: float, bold=False) -> list[str]:
    lines, cur = [], ""
    for word in s.split():
        trial = (cur + " " + word).strip()
        if cur and text_w(trial, size, bold=bold) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + ([cur] if cur else [])


class Canvas:
    def __init__(self, w: int, h: int, t: Theme):
        self.w, self.h, self.t = w, h, t
        self.out: list[str] = []

    def c(self, role: str) -> str:
        """Theme role name ('acc', 'blue_soft', ...) or a literal colour."""
        return getattr(self.t, role) if hasattr(self.t, role) else role

    # ---- primitives -------------------------------------------------
    def rect(self, x, y, w, h, fill="cell", stroke=None, r=8, sw=1.5, dash=False, opacity=1):
        s = f' stroke="{self.c(stroke)}" stroke-width="{sw}"' if stroke else ""
        d = ' stroke-dasharray="5 4"' if dash else ""
        o = f' opacity="{opacity}"' if opacity != 1 else ""
        self.out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{self.c(fill)}"{s}{d}{o}/>')

    def circle(self, x, y, r, fill="cell", stroke=None, sw=2, dash=False):
        s = f' stroke="{self.c(stroke)}" stroke-width="{sw}"' if stroke else ""
        d = ' stroke-dasharray="5 4"' if dash else ""
        self.out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{self.c(fill)}"{s}{d}/>')

    def text(self, x, y, s, size=15, fill="ink", weight=400, anchor="start", mono=False, italic=False):
        fam = MONO if mono else SANS
        it = ' font-style="italic"' if italic else ""
        self.out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" font-weight="{weight}" '
                        f'fill="{self.c(fill)}" text-anchor="{anchor}"{it}>{esc(s)}</text>')

    def rich(self, x, y, parts, size=15, anchor="start"):
        """One line of text built from (text, colour, weight, mono) parts."""
        spans = "".join(
            f'<tspan fill="{self.c(col)}" font-weight="{wt}"{" font-family=" + chr(34) + MONO + chr(34) if mono else ""}>{esc(s)}</tspan>'
            for s, col, wt, mono in parts)
        self.out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{SANS}" font-size="{size}" text-anchor="{anchor}" xml:space="preserve">{spans}</text>')

    def line(self, x1, y1, x2, y2, stroke="line", sw=1.5, dash=False):
        d = ' stroke-dasharray="5 4"' if dash else ""
        self.out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{self.c(stroke)}" stroke-width="{sw}" stroke-linecap="round"{d}/>')

    def arrow(self, x1, y1, x2, y2, stroke="mute", sw=2, head=9, dash=False, curve=0):
        a = atan2(y2 - y1, x2 - x1)
        col = self.c(stroke)
        d = ' stroke-dasharray="5 4"' if dash else ""
        ex, ey = x2 - cos(a) * head * 0.8, y2 - sin(a) * head * 0.8
        if curve:
            mx, my = (x1 + x2) / 2 - sin(a) * curve, (y1 + y2) / 2 + cos(a) * curve
            a = atan2(y2 - my, x2 - mx)
            ex, ey = x2 - cos(a) * head * 0.8, y2 - sin(a) * head * 0.8
            self.out.append(f'<path d="M{x1:.1f},{y1:.1f} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"{d}/>')
        else:
            self.out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"{d}/>')
        p = [(x2, y2), (x2 - head * cos(a - 0.45), y2 - head * sin(a - 0.45)), (x2 - head * cos(a + 0.45), y2 - head * sin(a + 0.45))]
        self.out.append('<polygon points="' + " ".join(f"{px:.1f},{py:.1f}" for px, py in p) + f'" fill="{col}"/>')

    def pill(self, x, y, s, fill="cell", ink="ink", stroke=None, size=14, weight=600, h=28):
        w = text_w(s, size, bold=weight >= 600) + 24
        self.rect(x, y, w, h, fill=fill, stroke=stroke, r=h / 2)
        self.text(x + w / 2, y + h / 2 + size * 0.36, s, size=size, fill=ink, weight=weight, anchor="middle")
        return w

    # ---- data structures ---------------------------------------------
    def array(self, x, y, values, cell=52, fills=None, inks=None, strokes=None, index=True, name=None, faded=()):
        """Row of cells. fills/inks/strokes map index -> theme role."""
        fills, inks, strokes = fills or {}, inks or {}, strokes or {}
        if name:
            self.text(x - 12, y + cell / 2 + 5, name, size=14, fill="mute", anchor="end", mono=True)
        for i, v in enumerate(values):
            cx = x + i * cell
            op = 0.35 if i in faded else 1
            self.rect(cx + 2, y, cell - 4, cell, fill=fills.get(i, "cell"), stroke=strokes.get(i, "line"),
                      r=8, sw=2 if i in strokes else 1.2, opacity=op)
            self.text(cx + cell / 2, y + cell / 2 + 6, v, size=18, fill=inks.get(i, "ink"), weight=600, anchor="middle", mono=True)
            if index:
                self.text(cx + cell / 2, y + cell + 17, str(i), size=12, fill="mute", anchor="middle", mono=True)
        return x + len(values) * cell

    def pointer(self, x, y, label, color="acc", up=True):
        """Label with a small arrow pointing down (up=True) at a cell top."""
        if up:
            self.text(x, y - 22, label, size=13, fill=color, weight=700, anchor="middle", mono=True)
            self.arrow(x, y - 17, x, y - 3, stroke=color, sw=2, head=7)
        else:
            self.arrow(x, y + 17, x, y + 3, stroke=color, sw=2, head=7)
            self.text(x, y + 32, label, size=13, fill=color, weight=700, anchor="middle", mono=True)

    def hashmap(self, x, y, pairs, title="seen", highlight=None, new=None, w=170):
        """Box of key -> value rows."""
        rows = max(1, len(pairs))
        h = 34 + rows * 26 + 8
        self.rect(x, y, w, h, fill="bg", stroke="line", r=10)
        self.text(x + 12, y + 22, title, size=13, fill="mute", weight=600, mono=True)
        if not pairs:
            self.text(x + 12, y + 50, "{ }  empty", size=14, fill="mute", mono=True)
        for j, (k, v) in enumerate(pairs):
            ry = y + 34 + j * 26
            if k == highlight:
                self.rect(x + 6, ry, w - 12, 24, fill="green_soft", r=6)
            elif k == new:
                self.rect(x + 6, ry, w - 12, 24, fill="blue_soft", r=6)
            col = "green" if k == highlight else "blue" if k == new else "ink"
            self.text(x + 14, ry + 17, f"{k} → {v}", size=15, fill=col, weight=600, mono=True)
        return h

    def tree(self, nodes, edges, r=20, fills=None, strokes=None, ghost=()):
        """nodes: {key: (x, y, label)}; edges: [(parent, child)]."""
        fills, strokes = fills or {}, strokes or {}
        for a, b in edges:
            (x1, y1, _), (x2, y2, _) = nodes[a], nodes[b]
            d = hypot(x2 - x1, y2 - y1)
            ux, uy = (x2 - x1) / d, (y2 - y1) / d
            self.line(x1 + ux * r, y1 + uy * r, x2 - ux * r, y2 - uy * r, stroke="line" if b in ghost else "mute",
                      sw=2, dash=b in ghost)
        for k, (x, y, label) in nodes.items():
            g = k in ghost
            self.circle(x, y, r, fill="bg" if g else fills.get(k, "cell"), stroke=strokes.get(k, "line" if g else "mute"),
                        sw=2, dash=g)
            self.text(x, y + 6, label, size=16, fill="mute" if g else "ink", weight=700, anchor="middle", mono=True)

    def grid(self, x, y, rows, cell=34, fills=None, strokes=None, inks=None, size=15, labels=False):
        """2D grid. fills/strokes/inks map (r, c) -> role."""
        fills, strokes, inks = fills or {}, strokes or {}, inks or {}
        for r, row in enumerate(rows):
            for c, v in enumerate(row):
                k = (r, c)
                self.rect(x + c * cell + 1.5, y + r * cell + 1.5, cell - 3, cell - 3, fill=fills.get(k, "cell"),
                          stroke=strokes.get(k, "line"), r=5, sw=2 if k in strokes else 1)
                if v not in (None, ""):
                    self.text(x + c * cell + cell / 2, y + r * cell + cell / 2 + size * 0.36, v, size=size,
                              fill=inks.get(k, "ink"), weight=600, anchor="middle", mono=True)
        if labels:
            for c in range(len(rows[0])):
                self.text(x + c * cell + cell / 2, y - 8, str(c), size=11, fill="mute", anchor="middle", mono=True)
            for r in range(len(rows)):
                self.text(x - 8, y + r * cell + cell / 2 + 4, str(r), size=11, fill="mute", anchor="end", mono=True)

    def nodes(self, x, y, vals, gap=96, nw=52, nh=40, fills=None, strokes=None, links=None, link_col=None,
              none_end=True, dash=()):
        """Linked list in a row. links: {i: j} (default i -> i+1); j == len(vals) is the None box.
        Returns the x centre of each box (None box last)."""
        fills, strokes, link_col = fills or {}, strokes or {}, link_col or {}
        n = len(vals)
        links = links if links is not None else {i: i + 1 for i in range(n if none_end else n - 1)}
        xs = [x + i * gap for i in range(n + 1)]
        for i, v in enumerate(vals):
            self.rect(xs[i], y, nw, nh, fill=fills.get(i, "cell"), stroke=strokes.get(i, "mute"), r=10, sw=2,
                      dash=i in dash)
            self.text(xs[i] + nw / 2, y + nh / 2 + 6, str(v), size=17, weight=700, anchor="middle", mono=True)
        if none_end:
            self.rect(xs[n], y, nw, nh, fill="bg", stroke="line", r=10, sw=2, dash=True)
            self.text(xs[n] + nw / 2, y + nh / 2 + 5, "None", size=13, fill="mute", weight=700, anchor="middle", mono=True)
        for a, b in links.items():
            col = link_col.get(a, "mute")
            if b > a:
                self.arrow(xs[a] + nw + 4, y + nh / 2, xs[b] - 4, y + nh / 2, stroke=col, sw=2.5 if a in link_col else 2)
            else:
                self.arrow(xs[a] - 4, y + nh / 2, xs[b] + nw + 4, y + nh / 2, stroke=col, sw=2.5 if a in link_col else 2)
        return [xx + nw / 2 for xx in xs]

    def bars(self, x, y, h, values, bw=40, gap=8, fills=None, labels=True, vmax=None):
        """Vertical bars standing on a baseline at y + h. Returns bar centre xs and the scale."""
        fills = fills or {}
        vmax = vmax or max(values)
        k = (h - 22) / vmax
        xs = []
        for i, v in enumerate(values):
            bx = x + i * (bw + gap)
            bh = v * k
            self.rect(bx, y + h - bh, bw, bh, fill=fills.get(i, "cell"), stroke="line" if i not in fills else None, r=4, sw=1)
            if labels:
                self.text(bx + bw / 2, y + h - bh - 6, str(v), size=13, fill="ink", weight=700, anchor="middle", mono=True)
            self.text(bx + bw / 2, y + h + 16, str(i), size=11, fill="mute", anchor="middle", mono=True)
            xs.append(bx + bw / 2)
        self.line(x - 4, y + h, x + len(values) * (bw + gap) - gap + 4, y + h, stroke="mute", sw=1.5)
        return xs, k

    def stack(self, x, y, items, w=56, ch=30, fills=None, label=None, cap=5):
        """Vertical stack, top of stack drawn highest; y is the bottom edge."""
        fills = fills or {}
        self.line(x - 4, y - cap * ch - 4, x - 4, y + 2, stroke="mute", sw=2)
        self.line(x + w + 4, y - cap * ch - 4, x + w + 4, y + 2, stroke="mute", sw=2)
        self.line(x - 4, y + 2, x + w + 4, y + 2, stroke="mute", sw=2)
        for i, v in enumerate(items):
            top = i == len(items) - 1
            self.rect(x + 1, y - (i + 1) * ch + 1, w - 2, ch - 3, fill=fills.get(i, "acc_soft" if top else "cell"),
                      stroke="acc" if top else "line", r=5, sw=1.5)
            self.text(x + w / 2, y - i * ch - ch / 2 + 4, str(v), size=15, weight=700, anchor="middle", mono=True)
        if label:
            self.text(x + w / 2, y + 22, label, size=13, fill="mute", weight=600, anchor="middle", mono=True)

    def span(self, x, y, x1, x2, label=None, color="mute", h=12):
        """A bracket under a range."""
        self.out.append(f'<path d="M{x1:.1f},{y:.1f} v{h / 2} H{x2:.1f} v{-h / 2}" fill="none" stroke="{self.c(color)}" stroke-width="2"/>')
        if label:
            self.text((x1 + x2) / 2, y + h / 2 + 18, label, size=13, fill=color, weight=700, anchor="middle")

    def svg(self, title: str) -> str:
        t = self.t
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" '
                f'role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>'
                f'<rect x="0.75" y="0.75" width="{self.w - 1.5}" height="{self.h - 1.5}" rx="14" fill="{t.bg}" stroke="{t.line}" stroke-width="1.5"/>'
                + "".join(self.out) + "</svg>\n")


# ---- shared figures ----------------------------------------------------

def banner(t: Theme, num: int, title: str, difficulty: str, tags: list[str], time: str, space: str, pattern: str) -> str:
    W = 960
    tab = max(180, len(str(num)) * 58 + 56)
    size = 34
    lines = wrap(title, size, W - tab - 60, bold=True)
    if len(lines) > 2:
        size = 28
        lines = wrap(title, size, W - tab - 60, bold=True)
    H = 150 + len(lines) * (size + 8)
    c = Canvas(W, H, t)
    # vermilion index tab, like a notebook divider
    c.out.append(f'<path d="M0.75,14.75 a14,14 0 0 1 14,-14 H{tab} V{H - 0.75} H14.75 a14,14 0 0 1 -14,-14 Z" fill="{t.acc}"/>')
    c.text(tab / 2, H / 2 + 30, str(num), size=96, fill="on_acc", weight=800, anchor="middle")
    x = tab + 34
    y = 52
    for ln in lines:
        c.text(x, y, ln, size=size, weight=700)
        y += size + 8
    y += 2
    dcol = {"Easy": "green", "Medium": "#bf8700" if t.name == "light" else "#d29922", "Hard": "#cf222e" if t.name == "light" else "#f85149"}[difficulty]
    px = x + c.pill(x, y, difficulty, fill=dcol, ink="on_acc", size=14) + 8
    for tag in tags:
        tw = text_w(tag, 13) + 24
        if px + tw > W - 24:
            break
        px += c.pill(px, y, tag, fill="bg", ink="mute", stroke="line", size=13, weight=500) + 8
    y += 58
    c.line(x, y - 22, W - 34, y - 22, stroke="line", sw=1)
    c.rich(x, y + 4, [("Time ", "mute", 500, False), (time, "ink", 700, True), ("     Space ", "mute", 500, False),
                      (space, "ink", 700, True), ("     Pattern ", "mute", 500, False), (pattern, "acc", 700, False)], size=16)
    return c.svg(f"{num}. {title} ({difficulty})")


def storyboard(t: Theme, title: str, rows: list, row_h: int = 130, W: int = 960, cap_w: int = 250) -> str:
    """Steps stacked top to bottom. rows: [(label, caption, draw(canvas, x, y, w, h), height?)]."""
    heights = [r[3] if len(r) > 3 else row_h for r in rows]
    H = 64 + sum(heights) + 12
    c = Canvas(W, H, t)
    c.text(28, 40, title, size=18, weight=700)
    y = 64
    for (label, caption, draw, *_), h in zip(rows, heights):
        c.line(24, y, W - 24, y, stroke="line", sw=1)
        c.text(28, y + 30, label, size=14, fill="acc", weight=700)
        for k, ln in enumerate(wrap(caption, 14, cap_w - 40)):
            c.text(28, y + 52 + k * 20, ln, size=14, fill="ink")
        draw(c, 28 + cap_w, y, W - cap_w - 56, h)
        y += h
    return c.svg(title)
