#!/usr/bin/env python3
"""Draw the platform figure on the organization page, in light and dark, wide and phone.

    python3 tools/platform_figures.py      # -> profile/img/platform-flow{,.dark,.phone,.phone.dark}.svg

The look follows the Drivers organization's figures: same palette, type and card style. Text widths are measured
with Pillow and Inter when both are installed, and estimated otherwise, so install them before changing a label.
"""
from __future__ import annotations

import pathlib
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "profile" / "img"
FONT = "Inter, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"

KICKER = "KOKEB LABS PLATFORM"
TITLE = "From learning to a fleet in the field"
SUBTITLE = "Learn the stack, build the device, then look after every unit from one place."
DESC = ("Four steps from left to right. Learn: the Embedded Linux Primer teaches how a board's Linux is built and "
        "leads into Pulsar. On the device: Pulsar, an embedded Linux for application processors, and kb-core, a "
        "firmware core for microcontrollers. Agent: Probe, on its way, runs on each Pulsar device and joins it to its "
        "fleet. "
        "In the cloud: Nebula, which shows every device, ships signed updates and rolls them out in waves.")

COLUMNS = [
    ("Learn", "blue", [("primer", "Embedded Linux Primer", ["build a board's Linux by hand", "free and open"])]),
    ("On the device", "teal", [("pulsar", "Pulsar", ["embedded Linux for", "application processors"]),
                               ("core", "kb-core", ["firmware core for", "microcontrollers"])]),
    ("Agent", "amber", [("probe", "Probe", ["joins each Pulsar", "device to its fleet", "~on its way"])]),
    ("In the cloud", "violet", [("nebula", "Nebula", ["see every device", "ship signed updates", "roll out in waves"])]),
]
LINKS = [("primer", "pulsar", "into"), ("pulsar", "probe", "runs"), ("probe", "nebula", "reports")]

THEMES = {
    "light": dict(bg="#FFFFFF", frame="#E2E7EE", kicker="#7A360E", title="#0E1726", sub="#566070", rule="#E2E7EE",
                  card="#FFFFFF", card_line="#738093", head="#0E1726", body="#2B3442", rail="#7C8798",
                  pill="#FFFFFF", pill_text="#566070",
                  tones={"blue": ("#EAF2FF", "#BCD2F9", "#2563EB", "#1E429F"),
                         "teal": ("#E6F6F4", "#A6DCD5", "#0B7A72", "#0B5F59"),
                         "amber": ("#FFF5E3", "#F1CF93", "#C26A05", "#8A3C0B"),
                         "violet": ("#F3EEFF", "#D5C5FA", "#7C3AED", "#5B21B6")}),
    "dark": dict(bg="#0E131A", frame="#283241", kicker="#F8D27A", title="#E8EDF3", sub="#9AA6B5", rule="#252F3C",
                 card="#151C26", card_line="#6C7889", head="#E8EDF3", body="#D2DAE4", rail="#6C7889",
                 pill="#0E131A", pill_text="#9AA6B5",
                 tones={"blue": ("#13233A", "#2B4C78", "#60A5FA", "#BFDBFE"),
                        "teal": ("#0F2A28", "#215A54", "#2BB3A3", "#A7F3E6"),
                        "amber": ("#2C2310", "#6A5220", "#FBBF24", "#FDE68A"),
                        "violet": ("#221A3A", "#4B3A82", "#A78BFA", "#DDD6FE")}),
}

try:
    from PIL import ImageFont

    _FONTS = {w: f"/usr/share/fonts/opentype/inter/Inter-{n}.otf"
              for w, n in ((400, "Regular"), (500, "Medium"), (700, "Bold"))}

    def width(text: str, size: float, weight: int = 400) -> float:
        return ImageFont.truetype(_FONTS[weight], int(round(size * 10))).getlength(text) / 10
except (ImportError, OSError):  # estimate: Inter averages a little over half an em per character
    def width(text: str, size: float, weight: int = 400) -> float:
        return len(text) * size * (0.58 if weight >= 700 else 0.54)


class Svg:
    def __init__(self, fid: str, w: float, h: float, t: dict):
        self.fid, self.w, self.h, self.t, self.parts = fid, w, h, t, []

    def add(self, s: str) -> None:
        self.parts.append(s)

    def text(self, x, y, s, size, fill, weight=400, anchor=None, spacing=None):
        if s.startswith("~"):  # a status note: muted and italic
            s, fill = s[1:], self.t["sub"]
            extra = ' font-style="italic"'
        else:
            extra = ""
        extra += (f' font-weight="{weight}"' if weight != 400 else "") + \
                (f' text-anchor="{anchor}"' if anchor else "") + (f' letter-spacing="{spacing}"' if spacing else "")
        self.add(f'<text x="{x:g}" y="{y:g}" font-size="{size:g}"{extra} fill="{fill}">{escape(s)}</text>')

    def rect(self, x, y, w, h, rx, fill, stroke=None, sw=1):
        st = f' stroke="{stroke}" stroke-width="{sw:g}"' if stroke else ""
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" fill="{fill}"{st}/>')

    def path(self, d):
        self.add(f'<path d="{d}" fill="none" stroke="{self.t["rail"]}" stroke-width="1.6" stroke-linecap="round" '
                 f'stroke-linejoin="round" marker-end="url(#{self.fid}-arrow)"/>')

    def pill(self, cx, cy, label, size):
        w = width(label, size, 500) + size * 1.2
        h = size * 1.7
        self.rect(cx - w / 2, cy - h / 2, w, h, h / 2, self.t["pill"])
        self.text(cx, cy + size * 0.36, label, size, self.t["pill_text"], 500, "middle")

    def render(self) -> str:
        t = self.t
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w:g}" height="{self.h:g}" '
                f'viewBox="0 0 {self.w:g} {self.h:g}" role="img" aria-labelledby="{self.fid}-title {self.fid}-desc" '
                f'font-family="{FONT}">\n<title id="{self.fid}-title">{escape(TITLE)}</title>\n'
                f'<desc id="{self.fid}-desc">{escape(DESC)}</desc>\n'
                f'<defs><marker id="{self.fid}-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" '
                f'markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{t["rail"]}"/>'
                f'</marker></defs>\n'
                f'<rect x="0.5" y="0.5" width="{self.w - 1:g}" height="{self.h - 1:g}" rx="16" fill="{t["bg"]}" '
                f'stroke="{t["frame"]}"/>\n')
        return head + "\n".join(self.parts) + "\n</svg>\n"


def wide(t: dict, fid: str) -> str:
    W, pad, colw = 1176, 32, 236
    gap = (W - 2 * pad - 4 * colw) / 3
    top, label_dy, cards_dy = 137.8, 25, 43
    title, line, cgap = 15, 13, 14

    def card_h(lines):
        return 50 + 18.8 * len(lines)

    col_h = cards_dy + max(sum(card_h(c[2]) for c in items) + cgap * (len(items) - 1)
                           for _, _, items in COLUMNS) + 14
    H = top + col_h + 30
    s = Svg(fid, W, H, t)
    s.text(pad, 44, KICKER, 12.5, t["kicker"], 700, spacing=1.2)
    s.text(pad, 77.3, TITLE, 26, t["title"], 700)
    s.text(pad, 103.8, SUBTITLE, 15, t["sub"])
    s.rect(pad, 119.8, W - 2 * pad, 1, 0, t["rule"])
    anchors, later = {}, []
    for i, (name, tone, items) in enumerate(COLUMNS):
        fill, stroke, bar, lab = t["tones"][tone]
        x = pad + i * (colw + gap)
        s.rect(x, top, colw, col_h, 14, fill, stroke, 1.2)
        later.append(lambda x=x, name=name, lab=lab: s.text(x + 16, top + label_dy, name.upper(), 13, lab, 700))
        y = top + cards_dy
        for cid, ctitle, lines in items:
            h = card_h(lines)
            cx, cw = x + 12, colw - 24
            later.append(lambda cx=cx, y=y, cw=cw, h=h, bar=bar, ctitle=ctitle, lines=lines: (
                s.rect(cx, y, cw, h, 10, t["card"], t["card_line"]),
                s.rect(cx, y + 8, 4, h - 16, 2, bar),
                s.text(cx + 20, y + 26.8, ctitle, title, t["head"], 700),
                [s.text(cx + 20, y + 51.6 + 18.8 * k, ln, line, t["body"]) for k, ln in enumerate(lines)]))
            anchors[cid] = (cx, cx + cw, y + h / 2)
            y += h + cgap
    for a, b, label in LINKS:
        x1, y1, x2, y2 = anchors[a][1], anchors[a][2], anchors[b][0], anchors[b][2]
        mid = (x1 + x2) / 2
        if abs(y1 - y2) < 0.5:
            s.path(f"M{x1 + 4:g} {y1:g} L{x2 + 4:g} {y2:g}")
        else:
            d = 8 if y2 > y1 else -8
            s.path(f"M{x1 + 4:g} {y1:g} L{mid - 8:g} {y1:g} Q{mid:g} {y1:g} {mid:g} {y1 + d:g} L{mid:g} {y2 - d:g} "
                   f"Q{mid:g} {y2:g} {mid + 8:g} {y2:g} L{x2 + 4:g} {y2:g}")
        later.append(lambda mid=mid, y1=y1, y2=y2, label=label: s.pill(mid, (y1 + y2) / 2, label, 12))
    for f in later:
        f()
    return s.render()


def phone(t: dict, fid: str) -> str:
    W, pad = 640, 28
    inner = W - 2 * pad
    title_lines = ["From learning to a fleet", "in the field"]
    sub_lines = ["Learn the stack, build the device, then", "look after every unit from one place."]
    head, line = 26, 22
    parts_y = 52
    s = Svg(fid, W, 0, t)
    s.text(pad, parts_y, KICKER, 18, t["kicker"], 700, spacing=1.6)
    y = parts_y + 46
    for ln in title_lines:
        s.text(pad, y, ln, 34, t["title"], 700)
        y += 42
    y += 2
    for ln in sub_lines:
        s.text(pad, y, ln, 22, t["sub"])
        y += 31
    s.rect(pad, y - 6, inner, 1.5, 0, t["rule"])
    y += 22
    arrow_gap = 64
    for i, (name, tone, items) in enumerate(COLUMNS):
        fill, stroke, bar, lab = t["tones"][tone]
        card_hs = [62 + 31 * len(c[2]) for c in items]
        col_h = 60 + sum(card_hs) + 16 * (len(items) - 1) + 18
        s.rect(pad, y, inner, col_h, 18, fill, stroke, 1.5)
        s.text(pad + 22, y + 38, name.upper(), 19, lab, 700, spacing=0.6)
        cy = y + 60
        for (cid, ctitle, lines), h in zip(items, card_hs):
            s.rect(pad + 16, cy, inner - 32, h, 12, t["card"], t["card_line"], 1.2)
            s.rect(pad + 16, cy + 10, 5, h - 20, 2.5, bar)
            s.text(pad + 42, cy + 40, ctitle, head, t["head"], 700)
            for k, ln in enumerate(lines):
                s.text(pad + 42, cy + 74 + 31 * k, ln, line, t["body"])
            cy += h + 16
        y += col_h
        if i < len(LINKS):
            x = W / 2
            s.path(f"M{x:g} {y + 6:g} L{x:g} {y + arrow_gap - 4:g}")
            s.pill(x, y + arrow_gap / 2, LINKS[i][2], 19)
            y += arrow_gap
    s.h = y + pad
    return s.render()


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for theme, suffix in (("light", ""), ("dark", ".dark")):
        t = THEMES[theme]
        (OUT / f"platform-flow{suffix}.svg").write_text(wide(t, "platform-flow"), encoding="utf-8")
        (OUT / f"platform-flow.phone{suffix}.svg").write_text(phone(t, "platform-flow-phone"), encoding="utf-8")


if __name__ == "__main__":
    main()
