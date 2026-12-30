"""The chart in the README (SVG) and the picture a shared link shows (PNG), drawn from the registered numbers."""
import io
from html import escape

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

from tss.stage import ROOT

COLORS = {"current": "#9a5b25", "approved": "#c08f00", "simple": "#d0629a", "glm": "#6f9a1c", "trees": "#00713d", "chance": "#b9c4ba"}
PAPER, INK, SOFT, SIGN = "#fbfcf8", "#17211b", "#4b5850", "#00553a"


def bars(n, methods):
    rows = [(m, name, n.value(f"main.{m}.share"), n(f"main.{m}.share")) for m, name in methods.items()]
    return rows + [("chance", "A random list", n.value("main.chance"), n("main.chance"))]


def chart(n, methods):
    """Plain SVG with its own background, so it reads the same on GitHub in light and dark."""
    rows, left, scale, step = bars(n, methods), 190, 850, 38
    height = 74 + step * len(rows)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {height}" width="800" height="{height}" role="img" aria-labelledby="t" '
           f'font-family="Overpass, Segoe UI, Helvetica, Arial, sans-serif" fill="{INK}">',
           '<title id="t">' + escape("Share of later crashes at the companies each method picked: " + ", ".join(f"{name} {text}" for _, name, _, text in rows)) + "</title>",
           f'<rect width="800" height="{height}" rx="8" fill="{PAPER}"/>',
           '<text x="24" y="36" font-size="18" font-weight="700">Share of later crashes at the companies each method picked</text>']
    for i, (m, name, value, text) in enumerate(rows):
        y, w = 60 + i * step, value * scale
        out += [f'<text x="24" y="{y + 16}" font-size="15">{escape(name)}</text>',
                f'<path d="M{left} {y}h{w - 4:.1f}q4 0 4 4v14q0 4 -4 4h-{w - 4:.1f}z" fill="{COLORS[m]}"/>',
                f'<text x="{left + w + 10:.1f}" y="{y + 17}" font-size="16" font-weight="700">{text}</text>']
    return "\n".join(out + ["</svg>"]) + "\n"


def lettering():
    """The site's own font, in a form Pillow can read."""
    font = TTFont(ROOT / "site" / "fonts" / "overpass.woff2")
    font.flavor = None
    data = io.BytesIO()
    font.save(data)

    def at(size, weight):
        f = ImageFont.truetype(io.BytesIO(data.getvalue()), size)
        f.set_variation_by_axes([weight])
        return f
    return at


def share(n, path):
    """1200 by 627, the size LinkedIn asks for."""
    font = lettering()
    im = Image.new("RGB", (1200, 627), PAPER)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 40, 1160, 330), 34, fill=SIGN)
    d.rounded_rectangle((52, 52, 1148, 318), 26, outline="white", width=5)
    d.multiline_text((92, 88), "Can public records point truck\ninspectors to the right companies?", font=font(58, 800), fill="white", spacing=20)
    d.text((92, 262), "Same number of trucks checked. Share of later crashes at the companies picked:", font=font(27, 500), fill="white")
    for y, m, name in ((375, "current", "Government's score"), (480, "trees", "Model from public records")):
        d.text((60, y + 14), name, font=font(34, 600), fill=INK)
        w = n.value(f"main.{m}.share") * 900
        d.rounded_rectangle((500, y, 500 + w, y + 66), 8, fill=COLORS[m])
        d.rectangle((500, y, 508, y + 66), fill=COLORS[m])
        d.text((500 + w + 18, y + 6), n(f"main.{m}.share"), font=font(48, 800), fill=INK)
    d.text((60, 572), f"More than half of the gap is mileage. Among fleets that drive about the same, it's {n('check.same_mileage.current.round')} to {n('check.same_mileage.trees.round')}.",
           font=font(25, 500), fill=SOFT)
    im.save(path, optimize=True)
