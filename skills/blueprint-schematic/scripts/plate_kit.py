"""Blueprint Schematic plate kit: builds one plate as SVG and prints it to a vector PDF.

Standard library only. The PDF step needs Chrome or Edge; QA needs poppler
(pdfinfo, pdfimages, pdftoppm, pdftotext). All geometry is in design units:
the long side of a plate is 6250, the PDF page places 256 units per inch.
"""

import html
import math
import os
import subprocess
import sys

LONG = 6250
UPM = 256  # design units per inch in the PDF page

THEMES = {
    "dark": dict(
        bg="#151516", panel="#161718", ink1="#FFFFFF", ink2="#C0C3C6", note="#BBBEC2", body="#A2AAB3",
        head="#A2AAB3", cap="#585B60", sub="#7A8086", dfn="#7A8086", mute="#3F4348", mark="#414549",
        brand="#6A6F75", rule="#585B60", faint="#232324", box="#414549", inner="#36393B", info="#242424",
        badge="#868686",
        official="#37A26E", entry="#4ADF97", mint="#6BFFB7", infra="#FFDE59", caution="#FF5757", mech="#CB6CE6",
        primary="#5170FF", aux="#91D4FA",
        t_official="#1B5036", t_entry="#1B5036", t_infra="#594D20", t_caution="#571F1F", t_mech="#502B5B",
        t_primary="#2E3D89", t_aux="#3A5766"),
    "light": dict(
        bg="#FDFDFD", panel="#FFFFFF", ink1="#000000", ink2="#BBBEC2", note="#585B60", body="#585B60",
        head="#35383B", cap="#A2AAB3", sub="#919598", dfn="#7A8086", mute="#B9BDC1", mark="#CDD4DD",
        brand="#A3AAB4", rule="#CDD4DD", faint="#F1F1F1", box="#CDD4DD", inner="#CDCDCD", info="#CDD4DD",
        badge="#CDD4DD",
        official="#177A4C", entry="#37A26E", mint="#4ADF97", infra="#7A6C00", caution="#D93025", mech="#9B30B9",
        primary="#2F4FD8", aux="#2F6F94",
        t_official="#B2D6C4", t_entry="#B2D6C4", t_infra="#D6CA9F", t_caution="#FEAAAA", t_mech="#E4B5F2",
        t_primary="#A7B7FE", t_aux="#CBE6F7"),
}
ROLES = ("official", "entry", "infra", "caution", "mech", "primary", "aux")

# type steps by cap height in design units
T1, T2, T3, T4, T5, T6 = 117, 62, 24, 21, 17, 14

FONTS = {  # family: (cap-height ratio, advance ratio) of the bold cut
    "Consolas": (0.638, 0.550), "Cascadia Mono": (0.693, 0.586), "DejaVu Sans Mono": (0.729, 0.602),
    "Menlo": (0.729, 0.602), "SF Mono": (0.729, 0.602), "Roboto Mono": (0.711, 0.600),
    "JetBrains Mono": (0.730, 0.600), "IBM Plex Mono": (0.698, 0.600), "Liberation Mono": (0.659, 0.600),
    "Courier New": (0.571, 0.600),
}
CANDIDATES = {
    "win32": ["Consolas", "Cascadia Mono", "DejaVu Sans Mono", "Liberation Mono", "Courier New"],
    "darwin": ["SF Mono", "Menlo", "Roboto Mono", "Courier New"],
}
DEFAULT_CANDIDATES = ["DejaVu Sans Mono", "Liberation Mono", "Noto Sans Mono", "Roboto Mono", "Courier New"]


def pick_font():
    """First candidate whose family file exists on this machine, else the last candidate."""
    cands = CANDIDATES.get(sys.platform, DEFAULT_CANDIDATES)
    fonts_dir = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts") if sys.platform == "win32" \
        else ("/System/Library/Fonts" if sys.platform == "darwin" else "/usr/share/fonts")
    needles = {"Consolas": "consolab", "Cascadia Mono": "CascadiaMono", "DejaVu Sans Mono": "DejaVuSansMono-Bold",
               "Liberation Mono": "LiberationMono-Bold", "Courier New": "courbd", "Menlo": "Menlo",
               "SF Mono": "SFMono", "Roboto Mono": "RobotoMono", "Noto Sans Mono": "NotoSansMono"}
    for name in cands:
        tip = needles.get(name, name.replace(" ", ""))
        for root, _, files in os.walk(fonts_dir):
            if any(tip.lower() in f.lower() for f in files):
                return name
    return cands[-1]


class Plate:
    def __init__(self, w, h, theme="dark", font=None):
        self.w, self.h, self.theme, self.t = w, h, theme, THEMES[theme]
        self.font = font or pick_font()
        self.capr, self.advr = FONTS.get(self.font, (0.70, 0.60))
        self.family = "'%s', 'Cascadia Mono', Menlo, 'DejaVu Sans Mono', 'Liberation Mono', monospace" % self.font
        self.out = []

    # ---- measurements
    def fs(self, cap):
        return cap / self.capr

    def tw(self, s, cap, track=0):
        return len(s) * (self.advr * self.fs(cap) + track)

    def c(self, key):
        return self.t[key]

    def tint(self, role):
        return self.t["t_" + role]

    # ---- primitives (y is the cap top unless top=False)
    def text(self, x, y, s, cap=T4, color="ink1", anchor="start", weight="bold", track=0, top=True):
        size = self.fs(cap)
        self.out.append(
            '<text x="%.1f" y="%.1f" font-size="%.1f" font-weight="%s" fill="%s" text-anchor="%s" '
            'letter-spacing="%.1f">%s</text>'
            % (x, y + cap if top else y, size, weight, self.c(color), anchor, track, html.escape(s)))
        return len(s) * (self.advr * size + track)

    def run(self, x, y, parts, cap=T4, track=0):
        """Lay [(text, color), ...] along one baseline starting at x; returns the end x."""
        for s, color in parts:
            x += self.text(x, y, s, cap, color, track=track) - track
        return x

    def para(self, cx, y, lines, cap=T6, pitch=None, weight="bold", color="note"):
        """Centred block of uppercase lines, each a str or a list of (text, color) parts."""
        pitch = pitch or round(cap * 1.75)
        for i, line in enumerate(lines):
            parts = [(line, color)] if isinstance(line, str) else line
            width = sum(self.tw(s, cap) for s, _ in parts)
            self.run(cx - width / 2, y + i * pitch, parts, cap)
        return y + len(lines) * pitch

    def rect(self, x, y, w, h, stroke="box", sw=5, fill="none", dash=None):
        self.out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="%s" stroke-width="%s"%s/>'
                        % (x, y, w, h, fill if fill == "none" else self.c(fill), self.c(stroke), sw,
                           ' stroke-dasharray="%s"' % dash if dash else ""))

    def node(self, x, y, w, h, role=None, sw=5, stroke=None, fill="panel", dash=None):
        self.rect(x, y, w, h, stroke or ("t_" + role if role else "box"), sw, fill, dash)

    def display(self, cx, y, name, sub=None, third=None):
        """Big actor name with up to two caption lines under it; returns the y after the block."""
        self.text(cx, y, name, T2, "ink1", "middle")
        y += T2 + 22
        if sub:
            self.text(cx, y, sub, T5, "body", "middle")
            y += T5 + 18
        if third:
            self.text(cx, y, third, T6, "dfn", "middle", weight="normal")
            y += T6
        return y

    def step(self, cx, y, lines, role=None):
        """Borderless flow-step label: first line in the role hue, the rest in body ink."""
        parts = [[(lines[0], role or "body")]] + [[(s, "body")] for s in lines[1:]]
        return self.para(cx, y, parts, T5, pitch=29)

    def label(self, x, y, w, h, parts, role=None, cap=T4, fill="panel", pad=30):
        """Single-line outlined label; parts is a str or [(text, color), ...]. Raises if the text overflows."""
        parts = [(parts, role or "ink1")] if isinstance(parts, str) else parts
        width = sum(self.tw(s, cap) for s, _ in parts)
        if width > w - 2 * pad or cap > h - 36:  # 30 u side padding, 18 u top and bottom
            raise ValueError("label overflow: %r needs %.0fx%.0f, box is %.0fx%.0f" % (parts, width + 2 * pad, cap + 36, w, h))
        self.node(x, y, w, h, role, 5, fill=fill)
        self.run(x + (w - width) / 2, y + (h - cap) / 2, parts, cap)

    def tagrow(self, x, y, groups, role, cap=T6):
        """[ TAG ] [ TAG ] WORD: lists are bracketed, plain strings are bare words."""
        parts = []
        for g in groups:
            if isinstance(g, list):
                parts.append(("[", "mark"))
                parts += [(" " + wd, role) for wd in g]
                parts.append((" ]", "mark"))
            else:
                parts.append((" " + g, role))
        return self.run(x, y, [(s, c) for s, c in parts if s], cap)

    def fnote(self, x, y, n, role):
        """Filled circle footnote marker; (x, y) is the centre."""
        self.out.append('<circle cx="%.1f" cy="%.1f" r="9.5" fill="%s"/>' % (x, y, self.c(role)))
        self.text(x, y - 6, str(n), 12, "bg", "middle")

    def path(self, pts, role=None, color=None, style="solid", sw=4, arrow=None, tcap=None, bright=False):
        """Connector. Role lines are drawn in the role's dark tint unless bright=True.
        arrow: "end" or "start"; tcap (T-shaped end cap): "end", "start" or "both"."""
        col = (self.c(role) if bright else self.tint(role)) if role else self.c(color or "mark")
        dash = {"dotted": ' stroke-dasharray="5 5"', "dashed": ' stroke-dasharray="24 14"'}.get(style, "")
        d = "M " + " L ".join("%.1f %.1f" % p for p in pts)
        self.out.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (d, col, sw, dash))
        def frame(tip, other):
            ux, uy = tip[0] - other[0], tip[1] - other[1]
            n = math.hypot(ux, uy) or 1
            return ux / n, uy / n, -uy / n, ux / n

        if arrow:  # small open chevron at the end ("end") or the start ("start") of the path
            (ax, ay), (bx, by) = (pts[-1], pts[-2]) if arrow == "end" else (pts[0], pts[1])
            dx, dy, nx, ny = frame((ax, ay), (bx, by))
            self.out.append('<path d="M %.1f %.1f L %.1f %.1f L %.1f %.1f" fill="none" stroke="%s" stroke-width="3"/>'
                            % (ax - 26 * dx + 13 * nx, ay - 26 * dy + 13 * ny, ax, ay,
                               ax - 26 * dx - 13 * nx, ay - 26 * dy - 13 * ny, col))
        ends = [e for e in (("end", pts[-1], pts[-2]), ("start", pts[0], pts[1])) if tcap in (e[0], "both")]
        for _, (ax, ay), (bx, by) in ends:  # T-shaped end cap
            dx, dy, nx, ny = frame((ax, ay), (bx, by))
            self.out.append('<path d="M %.1f %.1f L %.1f %.1f" stroke="%s" stroke-width="%s"/>'
                            % (ax + 11 * nx, ay + 11 * ny, ax - 11 * nx, ay - 11 * ny, col, sw))

    def band(self, cx, y, label, x0, x1, role=None):
        """Section title sitting on a thin rule from x0 to x1 (numbered band header)."""
        w = self.tw(label, T4)
        self.path([(x0, y + 10), (cx - w / 2 - 30, y + 10)], color="rule")
        self.path([(cx + w / 2 + 30, y + 10), (x1, y + 10)], color="rule")
        self.text(cx, y, label, T4, role or "head", "middle")
        return y + 10

    def rail(self, x, y0, y1, labels, role=None, step=None, align=None):
        """Dotted vertical time spine with square ticks; labels sit right of the spine.
        align = y of the first tick centre (default y0 + step / 2)."""
        step = step or (y1 - y0) / len(labels)
        first = y0 + step / 2 if align is None else align
        self.path([(x, first - step / 2), (x, y1)], role=role, color="head", style="dotted", arrow="end")
        for i, label in enumerate(labels):
            cy = first + i * step
            self.out.append('<rect x="%.1f" y="%.1f" width="12" height="12" fill="%s"/>'
                            % (x - 6, cy - 6, self.c(role or "head")))
            self.text(x + 24, cy - T5 / 2, label, T5, role or "body")

    def table(self, x, y, widths, header, rows, cap=T6):
        """Lightly ruled table: underlined header row, faint row rules, optional hue per row.
        rows: list of (cells, role-or-None); a cell is a str or [(text, color), ...]."""
        right = x + sum(widths)

        def row(yy, cells, color):
            for (cx0, cw), cell in zip(zip([x + sum(widths[:i]) for i in range(len(widths))], widths), cells):
                parts = [(cell, color)] if isinstance(cell, str) else cell
                if sum(self.tw(s, cap) for s, _ in parts) > cw:
                    raise ValueError("table cell overflow: %r is wider than %d" % (parts, cw))
                self.run(cx0, yy, parts, cap)
            return yy + cap

        y = row(y, header, "head") + 4
        self.path([(x, y), (right, y)], color="rule")
        for cells, role in rows:
            y = row(y + 22, cells, role or "body") + 22
            self.path([(x, y), (right, y)], color="faint")
        return y

    def taccount(self, x, y, w, h, left, right, rows, cap=T6):
        """Two-column account on a T: solid centre divider, underlined titles, tinted amount panels.
        rows: list of (left-cell-or-None, right-cell-or-None); a cell is (text, role)."""
        self.node(x, y, w, h, stroke="box")
        mid = x + w / 2
        self.path([(mid, y + 30), (mid, y + h - 30)], color="rule")
        for title, cx in ((left, x + w / 4), (right, x + 3 * w / 4)):
            self.text(cx, y + 50, title, T4, "head", "middle")
            self.path([(cx - w / 4 + 40, y + 84), (cx + w / 4 - 30, y + 84)], color="rule")
        yy = y + 120
        for lcell, rcell in rows:
            for cx0, cell in ((x, lcell), (mid, rcell)):
                if cell:
                    self.rect(cx0 + 40, yy - 12, w / 2 - 80, cap + 30, "t_" + cell[1], 0, fill="t_" + cell[1])
                    self.text(cx0 + 60, yy, cell[0], cap, cell[1])
            yy += cap + 60

    def strike(self, x, y, s, role="caution", cap=T5):
        """Cancelled item: small X, the label, and a line through it."""
        self.path([(x, y), (x + 16, y + 16)], role=role, bright=True)
        self.path([(x + 16, y), (x, y + 16)], role=role, bright=True)
        self.text(x + 34, y - 1, s, cap, role)
        self.path([(x + 30, y + cap / 2 - 1), (x + 30 + self.tw(s, cap), y + cap / 2 - 1)], role=role, sw=3, bright=True)

    def checklist(self, x, y, items, role="official", cap=T5, pitch=44):
        """Items each led by a small check glyph in the role hue."""
        for i, item in enumerate(items):
            yy = y + i * pitch
            self.path([(x, yy + 9), (x + 8, yy + 17), (x + 22, yy + 1)], role=role, bright=True)
            self.run(x + 40, yy, [(item, "body")] if isinstance(item, str) else item, cap)
        return y + len(items) * pitch

    def info(self, x, y, w, lines, role=None, cap=T6):
        """Bordered note with an i badge on the top border; returns the y after the box."""
        pitch = round(cap * 1.75)
        widest = max(sum(self.tw(s, cap) for s, _ in (([(line, role or "note")] if isinstance(line, str) else line)))
                     for line in lines)
        if widest > w - 2 * 30:
            raise ValueError("info box overflow: widest line is %.0f, box is %.0f" % (widest, w))
        h = 2 * 30 + len(lines) * pitch
        self.node(x, y, w, h, None, 4, stroke="t_" + role if role else "info")
        self.out.append('<circle cx="%.1f" cy="%.1f" r="12" fill="%s"/>'
                        % (x + w / 2, y, self.c(role or "sub")))
        self.text(x + w / 2, y - 7, "i", 14, "bg", "middle")
        self.para(x + w / 2, y + 30, lines, cap, pitch, color="note" if not role else role)
        return y + h

    def colhead(self, cx, y, title, caption, x0, x1, rule_y=None):
        """Column header: title, caption lines, then the rule with boundary ticks and a left chevron."""
        rule_y = rule_y or y + 52
        self.text(cx, y, title, T4, "head", "middle")
        for i, line in enumerate(caption):  # caption lines sit below the rule
            self.text(cx, rule_y + 19 + i * 25, line, T6, "cap", "middle")
        self.path([(x0, rule_y), (x1, rule_y)], color="rule")
        for tx in (x0, x1):
            self.path([(tx, rule_y - 12), (tx, rule_y + 12)], color="faint")
        self.out.append('<path d="M %.1f %.1f L %.1f %.1f L %.1f %.1f" fill="none" stroke="%s" stroke-width="3"/>'
                        % (x0 + 18, rule_y - 20, x0, rule_y, x0 + 18, rule_y + 20, self.c("cap")))

    def start(self, x, y):
        """START HERE box, 147 x 112; returns (left edge, right edge, centre y)."""
        self.rect(x, y, 147, 112, "t_entry", 4)
        self.para(x + 147 / 2, y + 27, ["START", "HERE"], 21, pitch=36, color="entry")
        return x, x + 147, y + 56

    def lockup(self, x, y, name):
        """Publisher lockup: ring mark, tracked wordmark, underline rule."""
        self.out.append('<circle cx="%.1f" cy="%.1f" r="35" fill="none" stroke="%s" stroke-width="4"/>'
                        '<path d="M %.1f %.1f L %.1f %.1f L %.1f %.1f" fill="none" stroke="%s" stroke-width="4"/>'
                        % (x + 35, y + 35, self.c("brand"), x + 18, y + 40, x + 31, y + 52, x + 54, y + 20, self.c("brand")))
        track = 7
        self.text(x + 110, y + 26, name, T4, "brand", track=track)
        self.path([(x + 110, y + 69), (x + 110 + self.tw(name, T4, track) - track, y + 69)], color="brand")

    def legend_term(self, x, y, parts, definition, cap=20):
        """Definition-list entry: bold term (with coloured key words), then small grey definition lines."""
        self.run(x, y, parts, cap)
        for i, line in enumerate(definition):
            self.text(x, y + cap + 14 + i * 25, line, T6, "dfn", weight="normal")
        return y + cap + 14 + len(definition) * 25 + 12

    def footer(self, left, right, y=None):
        y = y if y is not None else self.h - 500
        self.text(100, y, left, T5, "mute")
        self.text(self.w - 100, y, right, T5, "mute", "end")

    def bracket(self, x, y, role, width=120, drop=50):
        """Thin stepped connector dropping from a heading to its tag row."""
        self.path([(x, y), (x, y + drop), (x + width, y + drop), (x + width, y + drop - 24)], role=role, sw=4)

    # ---- output
    def svg(self, title):
        body = "".join(self.out)
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%.5fin" height="%.5fin" '
                'font-family="%s" text-rendering="geometricPrecision">'
                '<rect width="%d" height="%d" fill="%s"/>%s</svg>'
                % (self.w, self.h, self.w / UPM, self.h / UPM, self.family, self.w, self.h, self.c("bg"), body))

    def write(self, stem, title="Plate"):
        """Write <stem>.svg and <stem>.html; returns the html path."""
        svg = self.svg(title)
        with open(stem + ".svg", "w", encoding="utf-8") as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n' + svg)
        page = "@page { size: %.5fin %.5fin; margin: 0; }" % (self.w / UPM, self.h / UPM)
        doc = ('<!doctype html><html><head><meta charset="utf-8"><title>%s</title><style>%s'
               'html,body{margin:0;padding:0;background:%s}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}'
               'svg{display:block}</style></head><body>%s</body></html>'
               % (html.escape(title), page, self.c("bg"), svg))
        with open(stem + ".html", "w", encoding="utf-8") as f:
            f.write(doc)
        return stem + ".html"


def to_pdf(html_path, pdf_path):
    """Print an HTML file to PDF with headless Chrome, falling back to Edge. Returns the browser used."""
    html_path, pdf_path = os.path.abspath(html_path), os.path.abspath(pdf_path)
    pf = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    pe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    profile = os.path.join(os.path.dirname(pdf_path), "headless-profile")
    for exe, flags in ((pf, ["--headless=new", "--disable-gpu"]), (pe, ["--headless", "--disable-gpu", "--no-first-run"])):
        if not os.path.exists(exe):
            continue
        subprocess.run([exe] + flags + ["--no-pdf-header-footer", "--user-data-dir=" + profile,
                                        "--print-to-pdf=" + pdf_path, "file:///" + html_path.replace("\\", "/")],
                       capture_output=True, timeout=120)
        if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 0:
            return "Chrome" if exe == pf else "Edge"
    raise SystemExit("no PDF produced: need Chrome or Edge")
