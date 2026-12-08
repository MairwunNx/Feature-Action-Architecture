"""Draws the social previews of Feature-Action Architecture: the picture a link to the repository shows
in Telegram, X, or Slack.

    python3 tools/social.py            # every preview
    python3 tools/social.py faa-split  # only this one

Each preview lands in docs/social as <name>.svg and <name>.png, 1280 × 640 and under 1 MB, as GitHub asks.
One of them also becomes docs/social/banner.webp, the picture at the top of README.md and README.RU.md.
Headless Chrome renders the PNG: set CHROME when it lives elsewhere. Pillow writes the WebP. Upload the PNG by hand in
Settings → General → Social preview: GitHub has no API for it.
"""
import html
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "social"
W, H = 1280, 640

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "'SF Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
EMOJI = "'Apple Color Emoji', 'Segoe UI Emoji', 'Noto Color Emoji', sans-serif"

# The dark accents of tools/diagrams.py: each layer keeps its colour here too.
BG, FG, MUTED, BORDER, CARD = "#0d1117", "#e6edf3", "#9198a1", "#30363d", "#161b22"
ACCENT = dict(app="#4493f8", features="#ab7df8", entities="#3fb950", shared="#f0883e")


def esc(s):
    return html.escape(s, quote=True)


def text(x, y, s, size, color=FG, weight=400, anchor="start", family=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{esc(family)}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def background(glows):
    """The page of GitHub's dark theme, a faint dot grid, and soft coloured glows."""
    defs = ['<pattern id="dots" width="32" height="32" patternUnits="userSpaceOnUse">'
            '<circle cx="2" cy="2" r="1.4" fill="#ffffff" fill-opacity="0.07"/></pattern>']
    body = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', f'<rect width="{W}" height="{H}" fill="url(#dots)"/>']
    for i, (cx, cy, r, color, opacity) in enumerate(glows):
        defs.append(f'<radialGradient id="glow{i}"><stop offset="0" stop-color="{color}" stop-opacity="{opacity}"/>'
                    f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')
        body.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#glow{i})"/>')
    return defs, body



def chip(x, y, label, color, size=26, pad=22, h=None, filled=False):
    """A rounded label in the colour of its entity. Returns the markup and the width."""
    w = round(len(label) * size * 0.58 + pad * 2)
    h = h or round(size * 2.05)
    fill = f'fill="{color}" fill-opacity="{0.95 if filled else 0.14}"'
    out = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2:g}" {fill} stroke="{color}" stroke-width="2"/>'
           + text(x + w / 2, y + h / 2 + size * 0.36, label, size, color=BG if filled else color, weight=700, anchor="middle"))
    return out, w


def arrow(x1, x2, y, color=MUTED):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2 - 10}" y2="{y}" stroke="{color}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M{x2 - 12} {y - 8} L{x2} {y} L{x2 - 12} {y + 8} Z" fill="{color}"/>')


def chain(cx, y, items, size=26, gap=56):
    """Chips joined by arrows, centred on cx."""
    widths = [chip(0, 0, label, color, size)[1] for label, color in items]
    total = sum(widths) + gap * (len(items) - 1)
    x, parts = cx - total / 2, []
    h = round(size * 2.05)
    for i, (label, color) in enumerate(items):
        markup, w = chip(round(x), y, label, color, size)
        parts.append(markup)
        if i < len(items) - 1:
            parts.append(arrow(round(x + w + 10), round(x + w + gap - 10), y + h / 2))
        x += w + gap
    return parts


def svg(title, defs, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<title>{esc(title)}</title><defs>{"".join(defs)}</defs>{"".join(body)}</svg>\n')


def chrome():
    for path in (os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                 shutil.which("google-chrome"), shutil.which("chromium")):
        if path and os.path.exists(path):
            return path
    raise SystemExit("no Chrome to render the PNG: set CHROME to its binary")


def render(name, markup):
    """Writes <name>.svg and renders it to <name>.png with headless Chrome, at the size GitHub asks for."""
    OUT.mkdir(parents=True, exist_ok=True)
    source = OUT / f"{name}.svg"
    source.write_text(markup, encoding="utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        page = pathlib.Path(tmp) / "page.html"
        page.write_text(f'<!doctype html><html><body style="margin:0;background:{BG}">{markup}</body></html>', encoding="utf-8")
        shot = pathlib.Path(tmp) / "shot.png"
        subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        f"--window-size={W},{H}", f"--screenshot={shot}", page.as_uri()],
                       check=True, capture_output=True)
        shutil.copyfile(shot, OUT / f"{name}.png")
    size = (OUT / f"{name}.png").stat().st_size
    print(f"{name}.png  {size // 1024} KB")
    if size > 1024 * 1024:
        raise SystemExit(f"{name}.png is over 1 MB, the limit of GitHub")


def banner(name):
    """Turns the preview <name> into docs/social/banner.webp, the picture at the top of both READMEs."""
    from PIL import Image
    target = OUT / "banner.webp"
    Image.open(OUT / f"{name}.png").convert("RGB").save(target, "WEBP", quality=90, method=6)
    print(f"banner.webp  {target.stat().st_size // 1024} KB, from {name}")


def main(previews, readme):
    """Renders the previews named on the command line, or all of them, and the README banner from the preview readme."""
    wanted = sys.argv[1:] or list(previews)
    for name in wanted:
        if name not in previews:
            raise SystemExit(f"unknown preview {name}, known: {', '.join(previews)}")
        render(name, previews[name]())
    if readme in wanted:
        banner(readme)


def title_defs():
    return ['<linearGradient id="title" x1="0" y1="0" x2="1" y2="0">'
            '<stop offset="0" stop-color="#ffb86b"/><stop offset="0.5" stop-color="#f77fbe"/><stop offset="1" stop-color="#ab7df8"/></linearGradient>']


STACKS = "TypeScript · Go · Kotlin · Java · Python · C# · F# · PHP · Rust"


def faa_hero():
    defs, body = background([(160, 80, 460, "#f0883e", 0.30), (1140, 590, 460, "#ab7df8", 0.30), (1160, 60, 300, "#3fb950", 0.12)])
    defs += title_defs()
    pill = "A backend architecture for any language"
    pw = chip(0, 0, pill, ACCENT["shared"], 22)[1]
    body.append(chip(round(640 - pw / 2), 70, pill, ACCENT["shared"], 22)[0])
    body.append(f'<text x="640" y="232" text-anchor="middle" font-size="96" font-weight="800" font-family="{esc(SANS)}" letter-spacing="-3">'
                f'<tspan font-family="{esc(EMOJI)}" font-size="80">🍕</tspan><tspan dx="18" fill="url(#title)">Feature-Action</tspan></text>')
    body.append(text(640, 334, "Architecture", 96, color="url(#title)", weight=800, anchor="middle", extra='letter-spacing="-3"'))
    body.append(text(640, 400, "Slice the backend by feature. One action per scenario.", 38, weight=700, anchor="middle"))
    body += chain(640, 436, [("App", ACCENT["app"]), ("Features", ACCENT["features"]), ("Entities", ACCENT["entities"]),
                             ("Shared", ACCENT["shared"])], size=24, gap=50)
    body.append(text(640, 556, STACKS, 28, color=MUTED, weight=600, anchor="middle"))
    return svg("Feature-Action Architecture: slice the backend by feature, one action per scenario", defs, body)


TREE = [
    (0, "src/", None),
    (1, "app/", "app"), (2, "container.ts", "app"),
    (1, "features/", "features"), (2, "shorten-link/", "features"), (3, "shorten-link.action.ts", "features"),
    (3, "api/handler.ts", "features"), (2, "top-links/", "features"), (3, "db/queries.ts", "features"),
    (1, "entities/", "entities"), (2, "link/dal.ts", "entities"),
    (1, "shared/", "shared"), (2, "infra/db.ts", "shared"),
]


def tree(x, y, w, h):
    """A card with the source tree of a backend on FAA, each layer in its colour."""
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{CARD}" stroke="{BORDER}" stroke-width="2"/>']
    for i, color in enumerate(("#f85149", "#d29922", "#3fb950")):
        parts.append(f'<circle cx="{x + 28 + i * 22}" cy="{y + 26}" r="6" fill="{color}" fill-opacity="0.8"/>')
    for i, (depth, name, layer) in enumerate(TREE):
        color = ACCENT[layer] if layer else FG
        weight = 800 if depth == 1 else 600
        parts.append(text(x + 28 + depth * 24, y + 82 + i * 34, name, 20, color=color, weight=weight, family=MONO))
    return parts


def faa_split():
    defs, body = background([(240, 330, 420, "#f0883e", 0.24), (1160, 560, 440, "#ab7df8", 0.30), (900, 40, 300, "#3fb950", 0.12)])
    defs += title_defs()
    body += tree(70, 50, 430, 540)
    left = 560
    body.append(text(left, 146, "🍕", 72, family=EMOJI))
    body.append(text(left, 252, "Feature-Action", 80, color="url(#title)", weight=800, extra='letter-spacing="-2"'))
    body.append(text(left, 340, "Architecture", 80, color="url(#title)", weight=800, extra='letter-spacing="-2"'))
    for i, line in enumerate(("Slice the backend by feature.", "One action per scenario, explicit deps.")):
        body.append(text(left, 410 + i * 46, line, 32, weight=700))
    body.append(text(left, 528, "A pattern, not a framework. Fits any stack:", 24, color=MUTED, weight=600))
    body.append(text(left, 562, "TS · Go · Kotlin · Java · Python · C# · F# · PHP · Rust", 24, color=FG, weight=700))
    return svg("Feature-Action Architecture: slice the backend by feature, one action per scenario", defs, body)


if __name__ == "__main__":
    # faa-hero goes to Settings → Social preview: it reads as a thumbnail. faa-split tops the READMEs.
    main({"faa-hero": faa_hero, "faa-split": faa_split}, readme="faa-split")
