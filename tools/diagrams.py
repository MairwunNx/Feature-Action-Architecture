"""Draws the diagrams of Feature-Action Architecture in a light and a dark variant.

    python3 tools/diagrams.py               # every diagram
    python3 tools/diagrams.py layers flow   # only these

Each diagram lands in docs/images as <name>-light.svg and <name>-dark.svg. Markdown shows the pair through <picture>
with prefers-color-scheme. Pillow measures the text, so boxes fit their labels: install it with "pip install Pillow".

Every layer has one accent: App is blue, Features purple, Entities green, Shared orange.
"""
import html
import math
import os
import pathlib
import re
import sys

from PIL import ImageFont

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "images"

# ---------- Palette ----------

# Page colours of GitHub. The background matches the page, so the picture blends in when the themes agree
# and still reads as a card when they don't.
THEMES = {
    "light": dict(bg="#ffffff", fg="#1f2328", muted="#59636e", border="#d0d7de", line="#818b98", card="#f6f8fa",
                  tint="0.08", danger="#cf222e", on_solid="#ffffff"),
    "dark": dict(bg="#0d1117", fg="#e6edf3", muted="#9198a1", border="#30363d", line="#6e7681", card="#161b22",
                 tint="0.14", danger="#f85149", on_solid="#ffffff"),
}

# One accent per layer, readable as text on the page of its theme. The same hues as the diagrams of
# Capability Slice Architecture, so the two families of docs look alike.
ACCENTS = {
    "app": dict(light="#0969da", dark="#4493f8"),       # App: blue
    "features": dict(light="#8250df", dark="#ab7df8"),  # Features: purple
    "entities": dict(light="#1a7f37", dark="#3fb950"),  # Entities: green
    "shared": dict(light="#bc4c00", dark="#f0883e"),    # Shared: orange
}
# Numbered steps sit in a solid circle of neutral graphite: it takes no colour of a layer.
SOLID = dict(light="#1f2328", dark="#3d444d")

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"


def font(size, bold=False):
    """Helvetica on a Mac, its metric twin on Linux."""
    for path, index in (("/System/Library/Fonts/Helvetica.ttc", 1 if bold else 0),
                        ("/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf" % ("Bold" if bold else "Regular"), 0)):
        if os.path.exists(path):
            return ImageFont.truetype(path, size, index=index)
    raise SystemExit("no Helvetica or Liberation Sans to measure the text")


SLACK = 1.08  # browsers pick other fonts: leave room
_FONTS = {}


def tw(text, size, bold=False):
    key = (size, bold)
    if key not in _FONTS:
        _FONTS[key] = font(size, bold)
    return _FONTS[key].getlength(text) * SLACK


def wrap(text, size, limit, bold=False):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if tw(trial, size, bold) <= limit or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    return lines + [line]


# ---------- Drawing ----------

def keep_spaces(s):
    """SVG collapses a run of spaces and drops leading ones. No-break spaces keep them, so an indent in mono text survives."""
    return re.sub(r"^ +| {2,}", lambda m: "\xa0" * len(m.group()), s)


class Drawing:
    def __init__(self, theme, w, h, title, desc):
        self.t, self.theme, self.w, self.h, self.title, self.desc = THEMES[theme], theme, w, h, title, desc
        self.parts, self.style, self.markers = [], "", {}

    def accent(self, family):
        return ACCENTS[family][self.theme]

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=13, color=None, bold=False, anchor="start", mono=False, opacity=None):
        attrs = f'x="{x:g}" y="{y:g}" font-size="{size}" fill="{color or self.t["fg"]}"'
        if bold:
            attrs += ' font-weight="700"'
        if anchor != "start":
            attrs += f' text-anchor="{anchor}"'
        if mono:
            attrs += f' font-family="{MONO}"'
        if opacity:
            attrs += f' fill-opacity="{opacity}"'
        self.add(f"<text {attrs}>{html.escape(keep_spaces(s), quote=False)}</text>")

    def rect(self, x, y, w, h, fill="none", stroke=None, rx=10, sw=1.5, dash=None, fill_opacity=None, stroke_opacity=None):
        attrs = f'x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{fill}"'
        if fill_opacity:
            attrs += f' fill-opacity="{fill_opacity}"'
        if stroke:
            attrs += f' stroke="{stroke}" stroke-width="{sw}"'
        if stroke_opacity:
            attrs += f' stroke-opacity="{stroke_opacity}"'
        if dash:
            attrs += f' stroke-dasharray="{dash}"'
        self.add(f"<rect {attrs}/>")

    def path(self, points, color=None, dashed=False, arrow=True, sw=1.6):
        d = " ".join(("M" if i == 0 else "L") + f"{x:g} {y:g}" for i, (x, y) in enumerate(points))
        attrs = f'd="{d}" fill="none" stroke="{color or self.t["line"]}" stroke-width="{sw}" stroke-linejoin="round"'
        if dashed:
            attrs += ' stroke-dasharray="6 5"'
        if arrow:
            attrs += f' marker-end="url(#{self.marker(color or self.t["line"])})"'
        self.add(f"<path {attrs}/>")

    def marker(self, color):
        """One arrowhead per colour, defined once in <defs>."""
        if color not in self.markers:
            self.markers[color] = f"m{len(self.markers)}"
        return self.markers[color]

    def box(self, x, y, w, h, family=None, title="", sub="", solid=False, title_size=16):
        """A rounded box with a bold title and a muted line under it, both centred."""
        if solid:
            self.rect(x, y, w, h, fill=SOLID[self.theme], stroke=SOLID[self.theme])
            fg, muted, op = self.t["on_solid"], self.t["on_solid"], "0.85"
        elif family:
            accent = self.accent(family)
            self.rect(x, y, w, h, fill=accent, fill_opacity=self.t["tint"], stroke=accent, stroke_opacity="0.7")
            fg, muted, op = self.t["fg"], self.t["muted"], None
        else:
            self.rect(x, y, w, h, fill=self.t["card"], stroke=self.t["border"])
            fg, muted, op = self.t["fg"], self.t["muted"], None
        for s, size, bold in ((title, title_size, True), (sub, 13, False)):
            if s and tw(s, size, bold) + 20 > w:
                raise SystemExit(f"{self.title}: “{s}” does not fit a box {w} wide")
        cx = x + w / 2
        if sub:
            self.text(cx, y + h / 2 - 3, title, title_size, fg, bold=True, anchor="middle")
            self.text(cx, y + h / 2 + 17, sub, 13, muted, anchor="middle", opacity=op)
        else:
            self.text(cx, y + h / 2 + title_size * 0.35, title, title_size, fg, bold=True, anchor="middle")

    def step(self, cx, cy, n, label=None):
        """A numbered circle and the label to its right."""
        self.add(f'<circle cx="{cx:g}" cy="{cy:g}" r="11" fill="{SOLID[self.theme]}"/>')
        self.text(cx, cy + 4.5, str(n), 12, self.t["on_solid"], bold=True, anchor="middle")
        if label:
            self.text(cx + 19, cy + 5, label, 14)

    def cross(self, cx, cy, r=6, color=None):
        c = color or self.t["danger"]
        self.add(f'<path d="M{cx - r:g} {cy - r:g} L{cx + r:g} {cy + r:g} M{cx + r:g} {cy - r:g} L{cx - r:g} {cy + r:g}" '
                 f'stroke="{c}" stroke-width="2" stroke-linecap="round"/>')

    def svg(self):
        defs = "".join(
            f'<marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10z" fill="{color}"/></marker>'
            for color, mid in self.markers.items())
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" '
                f'font-family="{SANS}" role="img">\n'
                f"<title>{html.escape(self.title, quote=False)}</title>\n<desc>{html.escape(self.desc, quote=False)}</desc>\n")
        if self.style:
            head += f"<style>{self.style}</style>\n"
        if defs:
            head += f"<defs>{defs}</defs>\n"
        head += f'<rect width="{self.w}" height="{self.h}" rx="12" fill="{self.t["bg"]}"/>\n'
        return head + "\n".join(self.parts) + "\n</svg>\n"




# ---------- Diagrams ----------

LAYERS = [
    ("app", "App", "assembles everything", ["container", "routes", "server"]),
    ("features", "Features", "one user scenario each", ["shorten-link", "open-link", "top-links"]),
    ("entities", "Entities", "domain data and CRUD", ["link", "user"]),
    ("shared", "Shared", "infrastructure and helpers", ["infra", "lib", "api"]),
]


def chip(d, x, y, w, h, family, label):
    """A module inside a layer: the page colour, the accent of its layer, a mono label."""
    accent = d.accent(family)
    d.rect(x, y, w, h, fill=d.t["bg"], stroke=accent, stroke_opacity="0.8", rx=8)
    d.text(x + w / 2, y + h / 2 + 5, label, 14, d.t["fg"], anchor="middle", mono=True)


def forbidden(d, x1, x2, y):
    """A dashed red line with a cross in the middle: this import is not allowed."""
    d.path([(x1, y), (x2, y)], color=d.t["danger"], dashed=True, arrow=False)
    d.cross((x1 + x2) / 2, y, 6)


def layers(theme):
    w, band, gap, top = 900, 84, 40, 20
    h = top + band * 4 + gap * 3 + 74
    d = Drawing(theme, w, h, "The four layers of Feature-Action Architecture",
                "App assembles everything, Features hold one user scenario each, Entities own domain data and CRUD, Shared holds "
                "infrastructure and helpers. Every import points down. A feature never imports another feature, an entity never "
                "imports another entity, and nothing imports upward.")
    cw, cg, cx0 = 170, 56, 246
    for i, (family, name, sub, chips) in enumerate(LAYERS):
        y = top + i * (band + gap)
        accent = d.accent(family)
        d.rect(20, y, w - 40, band, fill=accent, fill_opacity=d.t["tint"], stroke=accent, stroke_opacity="0.6", rx=12)
        d.text(44, y + band / 2 - 2, name, 20, accent, bold=True)
        d.text(44, y + band / 2 + 19, sub, 13, d.t["muted"])
        for j, label in enumerate(chips):
            chip(d, cx0 + j * (cw + cg), y + 20, cw, band - 40, family, label)
        if family in ("features", "entities"):
            forbidden(d, cx0 + cw + 8, cx0 + cw + cg - 8, y + band / 2)
        if i < len(LAYERS) - 1:
            d.path([(130, y + band + 2), (130, y + band + gap - 3)])
            d.text(144, y + band + gap / 2 + 5, "imports", 13, d.t["muted"])
    ly = top + band * 4 + gap * 3 + 34
    d.path([(30, ly), (70, ly)])
    d.text(80, ly + 5, "imports go down only", 14)
    forbidden(d, 290, 330, ly)
    d.text(342, ly + 5, "never sideways: no feature imports a feature, no entity an entity", 14)
    return d


FLOW_DESC = ("The client sends POST /links to the handler. The handler parses the body and calls the shortenLink action. "
             "The action checks the URL, makes a code, and calls create on the link DAL, which runs an INSERT. "
             "The row comes back as a Link, the action returns the code and the short URL, and the handler answers 201 Created.")


def flow(theme):
    cols = [("Client", "", None), ("Handler", "parse · call · respond", "features"), ("Action", "the business logic", "features"),
            ("DAL", "CRUD only", "entities"), ("Database", "SQLite, Postgres, …", "shared")]
    w, step, x0 = 980, 190, 110
    msgs = [(0, 1, "POST /links", False), (1, 2, "shortenLink(url)", False), (2, 3, "create(code, url)", False), (3, 4, "INSERT", False),
            (4, 3, "row", True), (3, 2, "Link", True), (2, 1, "{ code, shortUrl }", True), (1, 0, "201 Created", True)]
    y0, dy = 124, 38
    h = y0 + dy * len(msgs) + 10
    d = Drawing(theme, w, h, "One request through the layers", FLOW_DESC)
    for i, (name, sub, family) in enumerate(cols):
        cx = x0 + i * step
        d.box(cx - 88, 20, 176, 62, family, name, sub, title_size=16)
        d.path([(cx, 84), (cx, h - 14)], color=d.t["border"], dashed=True, arrow=False)
    for i, (a, b, label, back) in enumerate(msgs):
        y = y0 + i * dy
        xa, xb = x0 + a * step, x0 + b * step
        sign = 1 if xb > xa else -1
        d.path([(xa + 4 * sign, y), (xb - 4 * sign, y)], dashed=back)
        d.text((xa + xb) / 2, y - 7, label, 13, d.t["muted"] if back else d.t["fg"], anchor="middle", mono=True)
    return d


SPLIT_DESC = ("Before: one LinkService class holds every scenario, the helpers, and the queries. After: each scenario becomes a "
              "feature with one action: shorten-link, open-link, and top-links with its own query. The link entity keeps only CRUD.")


def split(theme):
    w, h = 940, 390
    d = Drawing(theme, w, h, "A service becomes actions", SPLIT_DESC)
    d.text(30, 40, "Before: one service, every scenario", 15, d.t["muted"], bold=True)
    d.rect(30, 56, 300, 300, fill=d.t["card"], stroke=d.t["danger"], stroke_opacity="0.7", rx=12)
    d.text(52, 90, "class LinkService", 16, bold=True, mono=True)
    methods = ["shorten(url)", "open(code)", "top(limit)", "validateUrl(url)", "newCode()", "rankingQuery()", "sendWeeklyDigest()"]
    for i, m in enumerate(methods):
        d.text(66, 124 + i * 28, m, 14, mono=True)
    d.text(52, 336, "… 400 lines and growing", 13, d.t["muted"])
    d.path([(346, 206), (420, 206)], sw=2)
    d.text(383, 190, "split by", 13, d.t["muted"], anchor="middle")
    d.text(383, 230, "scenario", 13, d.t["muted"], anchor="middle")
    d.text(440, 40, "After: one feature, one action", 15, d.t["muted"], bold=True)
    feats = [("features/shorten-link/", "shorten-link.action · api/handler"),
             ("features/open-link/", "open-link.action · api/handler"),
             ("features/top-links/", "top-links.action · db/queries · api/handler")]
    for i, (title, sub) in enumerate(feats):
        y = 56 + i * 76
        accent = d.accent("features")
        d.rect(440, y, 470, 62, fill=accent, fill_opacity=d.t["tint"], stroke=accent, stroke_opacity="0.7", rx=10)
        d.text(460, y + 26, title, 15, accent, bold=True, mono=True)
        d.text(460, y + 47, sub, 13, d.t["muted"], mono=True)
    accent = d.accent("entities")
    d.rect(440, 294, 470, 62, fill=accent, fill_opacity=d.t["tint"], stroke=accent, stroke_opacity="0.7", rx=10)
    d.text(460, 320, "entities/link/", 15, accent, bold=True, mono=True)
    d.text(460, 341, "dal: create · findByCode · addClick", 13, d.t["muted"], mono=True)
    return d


WHERE = [
    ("A pure helper that knows no domain term", "shared", "shared/lib/"),
    ("A driver, the config, a port such as a mailer", "shared", "shared/infra/"),
    ("An HTTP primitive or a reusable middleware", "shared", "shared/api/"),
    ("The DB schema or generic CRUD of one entity", "entities", "entities/{name}/model, dal"),
    ("Domain logic or a query 2+ features use", "entities", "entities/{name}/lib/"),
    ("A query one feature needs, even a simple filter", "features", "features/{name}/db/"),
    ("Parse a request, call the action, respond", "features", "features/{name}/api/handler"),
    ("The business scenario itself", "features", "features/{name}/{verb}.action"),
]


def where(theme):
    w, row, y0 = 900, 48, 62
    h = y0 + row * len(WHERE) + 10
    d = Drawing(theme, w, h, "Where new code goes",
                "Ask from the top and stop at the first yes. " + " ".join(f"{q}: {p}." for q, _, p in WHERE))
    d.text(30, 36, "Ask from the top and stop at the first yes", 15, d.t["muted"], bold=True)
    for i, (question, family, place) in enumerate(WHERE):
        y = y0 + i * row
        d.step(42, y + 18, i + 1)
        d.text(64, y + 23, question, 15)
        d.path([(468, y + 18), (512, y + 18)])
        accent = d.accent(family)
        d.rect(518, y, 360, 36, fill=accent, fill_opacity=d.t["tint"], stroke=accent, stroke_opacity="0.7", rx=8)
        d.text(536, y + 23, place, 14, accent, bold=True, mono=True)
    return d


DIAGRAMS = {"layers": layers, "flow": flow, "split": split, "where": where}


def main():
    wanted = sys.argv[1:] or list(DIAGRAMS)
    OUT.mkdir(parents=True, exist_ok=True)
    for name in wanted:
        if name not in DIAGRAMS:
            raise SystemExit(f"unknown diagram {name}, known: {', '.join(DIAGRAMS)}")
        for theme in THEMES:
            (OUT / f"{name}-{theme}.svg").write_text(DIAGRAMS[name](theme).svg(), encoding="utf-8")
            print(f"{name}-{theme}.svg")


if __name__ == "__main__":
    main()
