"""Shared helpers for the UI design screens (icons, wordmark, shelving row view)."""
import itertools

_uid = itertools.count(1)

AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def ar(n):
    return str(n).translate(AR_DIGITS)


def page(title, body, w, h, extra_css="", lang="en", dir_="ltr", body_bg=None):
    bg = f"background:{body_bg};" if body_bg else ""
    return f"""<!doctype html>
<html lang="{lang}" dir="{dir_}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="viewport" content="width={w}">
<link rel="stylesheet" href="ui.css">
<style>html,body{{width:{w}px;height:{h}px;{bg}}}
{extra_css}</style>
</head>
<body>
{body}
</body>
</html>
"""


# ---------------------------------------------------------------- icons (24px grid, stroke)
_P = {
    "live": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 8v8M10.5 8v8M17 8v8"/>',
    "cycle": '<path d="M20 12a8 8 0 0 1-14.3 4.9M4 12a8 8 0 0 1 14.3-4.9"/><path d="M18.5 3v4.2h-4.2M5.5 21v-4.2h4.2"/>',
    "log": '<path d="M8 6h12M8 12h12M8 18h12"/><circle cx="4" cy="6" r="1"/><circle cx="4" cy="12" r="1"/><circle cx="4" cy="18" r="1"/>',
    "api": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.6-3.6 3.2-5.5 6.5-5.5s5.9 1.9 6.5 5.5"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18.5 14.8c1.7.8 2.7 2.5 3 5.2"/>',
    "settings": '<circle cx="12" cy="12" r="3"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "unlock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.7-1.5"/>',
    "wifi": '<path d="M2 9a15 15 0 0 1 20 0M5.5 12.5a10 10 0 0 1 13 0M9 16a5 5 0 0 1 6 0"/><circle cx="12" cy="19.5" r="1" fill="currentColor"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
    "download": '<path d="M12 4v11M7 10.5l5 5 5-5M4 20h16"/>',
    "filter": '<path d="M4 5h16l-6 7.5V19l-4 1.5v-8z"/>',
    "chev": '<path d="M7 10l5 5 5-5"/>',
    "chevr": '<path d="M10 7l5 5-5 5"/>',
    "chevl": '<path d="M14 7l-5 5 5 5"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "x": '<path d="M6 6l12 12M18 6L6 18"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "play": '<path d="M7 4.5v15l12-7.5z" fill="currentColor"/>',
    "pause": '<rect x="6" y="5" width="4" height="14" rx="1" fill="currentColor"/><rect x="14" y="5" width="4" height="14" rx="1" fill="currentColor"/>',
    "stopsq": '<rect x="6" y="6" width="12" height="12" rx="2" fill="currentColor"/>',
    "octagon": '<path d="M8.2 2.8h7.6l5.4 5.4v7.6l-5.4 5.4H8.2l-5.4-5.4V8.2z" fill="currentColor" stroke="none"/><path d="M8 12h8" stroke="#fff" stroke-width="2.6"/>',
    "globe": '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.6 3.5 5.4 3.5 8.5s-1 5.9-3.5 8.5c-2.5-2.6-3.5-5.4-3.5-8.5s1-5.9 3.5-8.5z"/>',
    "monitor": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    "db": '<ellipse cx="12" cy="5.5" rx="7.5" ry="2.8"/><path d="M4.5 5.5v13c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8v-13M4.5 12c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8"/>',
    "touch": '<rect x="2.5" y="4" width="19" height="13" rx="2"/><path d="M9 21h6"/><path d="M6 13l3-3 2.5 2.5L16 8" />',
    "button": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5" fill="currentColor"/>',
    "key": '<circle cx="8" cy="14" r="4.5"/><path d="M11.3 11L20 2.5M16.5 6l3 3M14 8.5l2 2"/>',
    "bolt": '<path d="M13 2.5L5 13.5h6l-1 8 8-11h-6z"/>',
    "cpu": '<rect x="6" y="6" width="12" height="12" rx="1.5"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 2.5v3M15 2.5v3M9 18.5v3M15 18.5v3M2.5 9h3M2.5 15h3M18.5 9h3M18.5 15h3"/>',
    "sensor": '<circle cx="12" cy="12" r="2.5" fill="currentColor"/><path d="M7.5 7.5a6.4 6.4 0 0 0 0 9M16.5 7.5a6.4 6.4 0 0 1 0 9M4.6 4.6a10.5 10.5 0 0 0 0 14.8M19.4 4.6a10.5 10.5 0 0 1 0 14.8"/>',
    "motor": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2.5"/><path d="M12 3.5v6M12 14.5v6M3.5 12h6M14.5 12h6"/>',
    "shield": '<path d="M12 2.8l7.5 3v6c0 4.6-3.2 8.1-7.5 9.4-4.3-1.3-7.5-4.8-7.5-9.4v-6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "minus": '<path d="M5 12h14"/>',
    "copy": '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5.5A1.5 1.5 0 0 0 14.5 4h-9A1.5 1.5 0 0 0 4 5.5v9A1.5 1.5 0 0 0 5.5 16H8"/>',
    "send": '<path d="M4 12l16-8-6 16-2.5-6.5z"/>',
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5h4"/>',
    "person": '<circle cx="12" cy="7" r="3.5"/><path d="M5 21c.5-4.5 3.2-7 7-7s6.5 2.5 7 7"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    "back": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    "more": '<circle cx="12" cy="5.5" r="1.4" fill="currentColor"/><circle cx="12" cy="12" r="1.4" fill="currentColor"/><circle cx="12" cy="18.5" r="1.4" fill="currentColor"/>',
    "refresh": '<path d="M20 11a8 8 0 1 0-2.3 5.7"/><path d="M20 4.5V11h-6.5"/>',
    "test": '<path d="M9 3h6M10 3v6.5L4.8 18.6A1.6 1.6 0 0 0 6.2 21h11.6a1.6 1.6 0 0 0 1.4-2.4L14 9.5V3"/><path d="M7.5 15h9"/>',
}


def icon(name, size=18, color="currentColor", sw=1.8, style=""):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" style="{style}">{_P[name]}</svg>')


def mark(size=28, color="#c49a45", bg=None):
    """Project mark: stacked vertical bars with one open gap (= an open aisle)."""
    bars = []
    xs = [3, 7.5, 12, 22.5, 27, 31.5]  # gap between 12 and 22.5
    for x in xs:
        bars.append(f'<rect x="{x}" y="7" width="3" height="22" rx="1"/>')
    back = f'<rect width="36" height="36" rx="9" fill="{bg}"/>' if bg else ""
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 36 36">{back}<g fill="{color}">{"".join(bars)}</g>'
            f'<rect x="16.2" y="16.5" width="4" height="4" rx="2" fill="#f2c230"/></svg>')


def wordmark(size=30, color="#c49a45", bg="rgba(196,154,69,.12)", t="Mobile Shelving Control", s="Najaf Museum"):
    return (f'<div class="wordmark">{mark(size, color, bg)}<div><div class="wm-t">{t}</div>'
            f'<div class="wm-s">{s}</div></div></div>')


# ---------------------------------------------------------------- shelving row (top view)
C = dict(ink="#1d232b", muted="#5b6573", faint="#8a94a1", line="#d9dee5", accent="#16233f",
         accent_soft="#e8ebf2", move="#e07a2f", move_soft="#fcebdd", sensor="#f2c230", go="#2f9e5b",
         stop="#c8372d")


def units_for(group, n_aisles):
    """Fixed end | mobile carriages (G..?) | fixed end. n_aisles gaps between n_aisles+1 units."""
    n_mob = n_aisles - 1
    letters = "FGHIJKLMNOPQ"[:n_mob]
    mob = [group + l for l in reversed(letters)]  # e.g. AN .. AF left to right
    return ["|FIX"] + mob + ["|FIX"]


def row_svg(units, gaps, W, H, *, moving=None, sensors=(), open_aisle=None, open_state="Open",
            aisle_word="Aisle", person_word="Person", num=str, compact=False, lamps=True, numbers=True,
            font="Inter, sans-serif", fixed_word="Fixed", tiny=False, closing=None):
    """units: list of labels ('|FIX' for a fixed shelf). gaps: open fraction per aisle (len(units)-1).
    moving: dict unit_index -> 'R' or 'L'. sensors: aisle numbers with person detected."""
    moving = moving or {}
    uid = next(_uid)
    pad = 4
    closed = 3 if compact else 4
    open_w = (W * (0.13 if compact else 0.125))
    gw = [closed + f * (open_w - closed) for f in gaps]
    n = len(units)
    u = (W - 2 * pad - sum(gw)) / n
    lamp_y = 7 if compact else 9
    top = (16 if compact else 21) if lamps else 2
    bot = H - ((16 if compact else 20) if numbers else 2)
    bh = bot - top
    endp = 5 if compact else 9
    fs = 9.5 if tiny else (10.5 if compact else 12)
    out = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" '
           f'font-family="{font}">']
    out.append(f'<defs><pattern id="h{uid}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
               f'<rect width="6" height="6" fill="#e2e6eb"/><line x1="0" y1="0" x2="0" y2="6" stroke="#cbd2da" stroke-width="2.4"/></pattern>'
               f'<filter id="g{uid}" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="2.2"/></filter></defs>')
    # floor + rails
    out.append(f'<rect x="0" y="{top-3}" width="{W}" height="{bh+6}" rx="6" fill="#f0f3f6"/>')
    for ry in (top + bh * 0.2, bot - endp - bh * 0.17):
        out.append(f'<line x1="2" y1="{ry:.1f}" x2="{W-2}" y2="{ry:.1f}" stroke="#cdd4dc" stroke-width="{1.5 if compact else 2}"/>')
    x = pad
    centers = []
    for i, lab in enumerate(units):
        mv = moving.get(i)
        if lab == "|FIX":
            out.append(f'<rect x="{x:.1f}" y="{top}" width="{u:.1f}" height="{bh}" rx="3" fill="url(#h{uid})" stroke="#aab4bf"/>')
            if not compact and u > 30:
                cx = x + u / 2
                cy = top + bh / 2
                out.append(f'<rect x="{cx-u/2+6:.1f}" y="{cy-9:.1f}" width="{u-12:.1f}" height="18" rx="4" fill="#f0f3f6"/>'
                           f'<text x="{cx:.1f}" y="{cy:.1f}" text-anchor="middle" '
                           f'dominant-baseline="central" font-size="10.5" font-weight="600" fill="{C["faint"]}">{fixed_word}</text>')
        else:
            fill, stroke, sw, tc = ("#e7ebf0", "#a3aebb", 1, "#3d4652")
            if mv:
                fill, stroke, sw, tc = (C["move_soft"], C["move"], 2 if not compact else 1.6, "#9a4a12")
            out.append(f'<rect x="{x:.1f}" y="{top}" width="{u:.1f}" height="{bh}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
            # spine (double-sided shelving)
            out.append(f'<line x1="{x+u/2:.1f}" y1="{top+4}" x2="{x+u/2:.1f}" y2="{bot-endp-3}" stroke="{stroke}" stroke-opacity=".45" stroke-dasharray="{"2 2" if compact else "3 3"}"/>')
            # end panel facing the corridor
            ep_fill = "#f6c9a4" if mv else "#d3d9e0"
            out.append(f'<rect x="{x+1:.1f}" y="{bot-endp:.1f}" width="{u-2:.1f}" height="{endp-1}" rx="2" fill="{ep_fill}"/>')
            if not compact and u >= 34:
                out.append(f'<circle cx="{x+u/2-5:.1f}" cy="{bot-endp/2-0.5:.1f}" r="2.3" fill="{C["go"]}"/>'
                           f'<circle cx="{x+u/2+5:.1f}" cy="{bot-endp/2-0.5:.1f}" r="2.3" fill="{C["stop"]}"/>')
            # label
            ly = top + bh * (0.66 if mv else 0.5)
            if not tiny or u > 16:
                out.append(f'<text x="{x+u/2:.1f}" y="{ly:.1f}" text-anchor="middle" dominant-baseline="central" font-size="{fs}" '
                           f'font-weight="700" fill="{tc}" style="paint-order:stroke" stroke="{fill}" stroke-width="3">{lab}</text>')
            if mv:
                ay = top + bh * (0.3 if not compact else 0.3)
                L = min(u * 0.62, 26 if not compact else 18)
                cx = x + u / 2
                d = 1 if mv == "R" else -1
                x0, x1 = cx - d * L / 2, cx + d * L / 2
                h = 5 if compact else 6.5
                out.append(f'<path d="M{x0:.1f} {ay:.1f}H{x1:.1f}M{x1-d*h:.1f} {ay-h:.1f}L{x1:.1f} {ay:.1f}L{x1-d*h:.1f} {ay+h:.1f}" '
                           f'stroke="{C["move"]}" stroke-width="{2.6 if not compact else 2.2}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        x += u
        if i < len(gw):
            g = gw[i]
            aisle = i + 1
            cx = x + g / 2
            centers.append((aisle, cx, g))
            if g > closed + 6:
                isopen = (aisle == open_aisle)
                occ = aisle in sensors
                gf = "#fbf3d6" if occ else (C["accent_soft"] if isopen else "#eef1f4")
                gs = "#d9a91a" if occ else (C["accent"] if isopen else "#b9c2cc")
                out.append(f'<rect x="{x+2:.1f}" y="{top+2}" width="{g-4:.1f}" height="{bh-4}" rx="4" fill="{gf}" stroke="{gs}" '
                           f'stroke-dasharray="4 3" stroke-width="1.3"/>')
                if g > 56 and not compact:
                    col = "#7a5d00" if occ else C["accent"]
                    out.append(f'<text x="{cx:.1f}" y="{top+bh*0.28:.1f}" text-anchor="middle" font-size="13" font-weight="800" fill="{col}">{aisle_word} {num(aisle)}</text>')
                    if isopen:
                        out.append(f'<text x="{cx:.1f}" y="{top+bh*0.28+16:.1f}" text-anchor="middle" font-size="11" font-weight="600" fill="{col}" fill-opacity=".85">{open_state}</text>')
                elif False:
                    out.append(f'<text x="{cx:.1f}" y="{top+bh*0.32:.1f}" text-anchor="middle" font-size="11" font-weight="800" fill="{"#7a5d00" if occ else C["accent"]}">{num(aisle)}</text>')
                if occ:
                    # top-view person + sensor beam across the aisle entrance
                    py = top + bh * (0.66 if not compact else 0.62)
                    s = 1 if not compact else 0.72
                    out.append(f'<circle cx="{cx:.1f}" cy="{py:.1f}" r="{16*s:.1f}" fill="{C["sensor"]}" fill-opacity=".45" filter="url(#g{uid})"/>'
                               f'<circle cx="{cx:.1f}" cy="{py:.1f}" r="{12*s:.1f}" fill="{C["sensor"]}" stroke="#c99a00" stroke-width="1.2"/>'
                               f'<circle cx="{cx:.1f}" cy="{py-4.2*s:.1f}" r="{3*s:.1f}" fill="#3a2f08"/>'
                               f'<path d="M{cx-6*s:.1f} {py+7*s:.1f}c0-4.2 2.6-6.6 {6*s:.1f}-6.6s{6*s:.1f} 2.4 {6*s:.1f} 6.6z" fill="#3a2f08"/>')
                    by = bot - endp - 2
                    out.append(f'<line x1="{x+2:.1f}" y1="{by:.1f}" x2="{x+g-2:.1f}" y2="{by:.1f}" stroke="{C["sensor"]}" stroke-width="2" stroke-dasharray="3 2"/>')
            x += g
    # lamps + numbers
    for aisle, cx, g in centers:
        if lamps:
            r = 4 if compact else 5
            if aisle in sensors:
                out.append(f'<circle cx="{cx:.1f}" cy="{lamp_y}" r="{r*2.1:.1f}" fill="{C["sensor"]}" fill-opacity=".55" filter="url(#g{uid})"/>'
                           f'<circle cx="{cx:.1f}" cy="{lamp_y}" r="{r}" fill="{C["sensor"]}" stroke="#b58a12"/>')
            else:
                out.append(f'<circle cx="{cx:.1f}" cy="{lamp_y}" r="{r-0.5}" fill="#fff" stroke="#c3cad3" stroke-width="1.2"/>')
        if numbers:
            ny = H - (5 if compact else 6)
            if aisle == open_aisle:
                pw = 22 if compact else 26
                out.append(f'<rect x="{cx-pw/2:.1f}" y="{ny-(11 if compact else 13)}" width="{pw}" height="{14 if compact else 17}" rx="{7 if compact else 8.5}" fill="{C["accent"]}"/>')
                out.append(f'<text x="{cx:.1f}" y="{ny-0.5}" text-anchor="middle" font-size="{fs-0.5}" font-weight="700" fill="#fff">{num(aisle)}</text>')
            else:
                out.append(f'<text x="{cx:.1f}" y="{ny-0.5}" text-anchor="middle" font-size="{fs-1}" font-weight="600" fill="{C["faint"]}">{num(aisle)}</text>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- canonical live state used across screens
def group_state(g):
    """Return kwargs for row_svg describing the live state of each group at 10:57."""
    if g == "A":
        units = units_for("A", 10)
        gaps = [0] * 10
        gaps[3] = 0.82   # aisle 4 opening
        gaps[6] = 0.18   # aisle 7 closing
        return dict(units=units, gaps=gaps, moving={4: "R", 5: "R", 6: "R"}, sensors={4}, open_aisle=4)
    if g == "B":
        units = units_for("B", 8)
        gaps = [0] * 8
        gaps[1] = 1
        return dict(units=units, gaps=gaps, sensors={2}, open_aisle=2)
    if g == "C":
        units = units_for("C", 8)
        gaps = [0] * 8
        gaps[4] = 1
        return dict(units=units, gaps=gaps, open_aisle=5)
    if g == "D":
        units = units_for("D", 5)
        gaps = [0] * 5
        gaps[2] = 1
        return dict(units=units, gaps=gaps, open_aisle=3)
