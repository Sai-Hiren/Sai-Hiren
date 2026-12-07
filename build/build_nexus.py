#!/usr/bin/env python3
"""Builds section 05 -- THE NEXUS EVENT -- and the three clickable contact tiles.

The profile now closes on a market tape instead of a staircase. Every candle is
real: the closes are his actual weekly contribution totals from build/stats.json,
which .github/workflows/refresh.yml rewrites every day at 04:17 UTC.

Writes:
    assets/body-05.svg        1200 x 700   the closing plate
    assets/link-github.svg     376 x  92   clickable brand tile
    assets/link-linkedin.svg   376 x  92
    assets/link-email.svg      376 x  92

The tiles are separate files on purpose: an SVG loaded through <img> cannot
carry a working hyperlink, so the README wraps each tile in <a>. That is the
only way the icons are genuinely clickable on GitHub.

All type is vector paths -- no dependency on an installed font, and no path
pointing at the build machine. Frame zero is the finished plate; every reveal
happens mid-loop.
"""
import os, sys, io, json, math, base64, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.normpath(os.path.join(HERE, "..", "assets"))
from textpaths import text_paths

# The font is embedded so there is no second file to upload and nothing to
# go missing on a scheduled run. text_paths() accepts a path or a file object.
_FONT_B64 = (
    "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"
    "UCpwKcx2mxM="
)
_FONT_BYTES = base64.b64decode(_FONT_B64)
FONT = io.BytesIO(_FONT_BYTES)

W, H = 1200, 714
T = 18.0

# ── palette: terminal amber + tape teal on near-black ─────────────────────
BONE = "#f6f1e6"
BONE_D = "#c9c2b4"
MUTE = "#8d8778"
DIM = "#4b463c"
FAINT = "#2c2822"
UP = "#ffb03a"
UP_HI = "#ffd48a"
DN = "#17c3b2"
EMBER = "#ff6a3d"
GOLD = "#ffcf7a"

# ── his real tape: the last 45 daily sessions ─────────────────────────────
STATS = json.load(open(os.path.join(HERE, "stats.json")))
DAYS = STATS["days"]
START = datetime.date.fromisoformat(STATS["start"])

# DAYS is the calendar grid, so its trailing partial week runs into the future
# with zeros. Count only days that have actually happened, or every section
# disagrees with the next one.
def _real(days):
    n = (datetime.date.today() - START).days + 1
    return days[:max(0, min(len(days), n))]
TOTAL = sum(_real(DAYS))

# 04 and 05 read the same file; if they ever print different totals the profile
# contradicts itself in public. Fail the build instead of shipping that.
if TOTAL != STATS["total_contributions"]:
    raise SystemExit(f"05 says {TOTAL} contributions, stats.json says "
                     f"{STATS['total_contributions']} - refusing to build")
SESS = 45
SESSIONS = []
for i in range(len(DAYS) - SESS, len(DAYS)):
    SESSIONS.append({"d": START + datetime.timedelta(days=i), "v": DAYS[i]})

PEAK = max(s["v"] for s in SESSIONS)
PI = max(range(len(SESSIONS)), key=lambda i: SESSIONS[i]["v"])
ACTIVE = [i for i, s in enumerate(SESSIONS) if s["v"] > 0]
FIRST_ACTIVE = ACTIVE[0] if ACTIVE else 0
LAST_ACTIVE = ACTIVE[-1] if ACTIVE else SESS - 1

# fifty-three weekly closes, for the small year overview
NWK = math.ceil(len(DAYS) / 7)
WEEKLY = [sum(DAYS[i * 7:(i + 1) * 7]) for i in range(NWK)]

# the account was opened 2026-07-08 (createEvent, verified). Fixed: never moves.
OPEN_LABEL = "08 JUL 2026"

# ── chart frame ───────────────────────────────────────────────────────────
PX0, PX1 = 48, 1088
PTOP, PBASE = 492, 654
SWEEP0, SWEEP_DUR = 0.4, T * 0.62      # the light crosses the plate here
MAXC = 50.0
YS = (PBASE - PTOP) / MAXC
PITCH = (PX1 - PX0) / SESS
BODYW = 13.0


def k(sec):
    return min(0.9995, max(0.0, sec / T))


def y_of(v):
    return PBASE - v * YS


def x_of(i):
    return PX0 + (i + 0.5) * PITCH


def txt(text, x, y, size, fill, track=0.06, opacity=1.0, anchor="start"):
    d, w = text_paths(FONT, text, size, track)
    if anchor == "end":
        x -= w
    elif anchor == "middle":
        x -= w / 2
    return (f'<g transform="translate({x:.1f},{y:.1f})"><path d="{d}" fill="{fill}" '
            f'opacity="{opacity}"/></g>'), w


def vlabel(text, x, y, size, fill, track=0.22, opacity=1.0):
    d, w = text_paths(FONT, text, size, track)
    return (f'<g transform="translate({x:.1f},{y + w / 2:.1f}) rotate(-90)">'
            f'<path d="{d}" fill="{fill}" opacity="{opacity}"/></g>'), w


def flap_title(text, x, y, size, track=0.30, fill="#ffd7a8"):
    """Split-flap: each letter collapses onto its baseline and snaps back on a
    stagger. Upright and complete at t=0."""
    out, cx = [], x
    for i, ch in enumerate(text):
        if ch == " ":
            cx += size * (0.30 + track)
            continue
        d, w = text_paths(FONT, ch, size, track)
        t0 = 0.45 + i * 0.050
        kts = [0.0, k(t0), k(t0 + 0.03), k(t0 + 0.16), k(t0 + 0.21), k(t0 + 0.34), 1.0]
        out.append(
            f'<g transform="translate({cx:.2f},{y:.1f})">'
            f'<g><path d="{d}" fill="{fill}" stroke="{fill}" stroke-width="0.5" stroke-linejoin="round"/>'
            f'<animateTransform attributeName="transform" type="scale" '
            f'values="1 1;1 1;1 0.04;1 0.04;1 1;1 1;1 1" '
            f'keyTimes="{";".join(f"{v:.4f}" for v in kts)}" '
            f'dur="{T}s" repeatCount="indefinite"/></g></g>')
        out.append(
            f'<rect x="{cx:.1f}" y="{y - 1.1:.1f}" width="{w:.1f}" height="1.5" fill="{GOLD}" opacity="0">'
            f'<animate attributeName="opacity" values="0;0;0.85;0;0;0" '
            f'keyTimes="0;{k(t0 + 0.15):.4f};{k(t0 + 0.19):.4f};{k(t0 + 0.27):.4f};'
            f'{k(t0 + 0.40):.4f};1" dur="{T}s" repeatCount="indefinite"/></rect>')
        cx += w
    return "".join(out), cx - x


# ── defs ──────────────────────────────────────────────────────────────────
def defs():
    o = ['''  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0.3" y2="1">
      <stop offset="0%" stop-color="#0a0c13"/>
      <stop offset="42%" stop-color="#06070b"/>
      <stop offset="100%" stop-color="#04050a"/>
    </linearGradient>
    <radialGradient id="halo" cx="0.72" cy="0.72" r="0.5">
      <stop offset="0%" stop-color="#ffb03a" stop-opacity="0.13"/>
      <stop offset="52%" stop-color="#ff6a3d" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="headGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#ffe0a8" stop-opacity="0.9"/>
      <stop offset="35%" stop-color="#ffb03a" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#ffb03a" stop-opacity="0"/>
    </radialGradient>''']
    for name, a, b in (("num", "#ffe3b0", "#e2762a"), ("q2", "#ffe6b4", "#ff8a35"),
                       ("up", "#ffd48a", "#ff9a2e"), ("dn", "#7ff0e6", "#12a294"),
                       ("thanks", "#fff8ea", "#ffcf7a")):
        o.append(f'''    <linearGradient id="{name}G" x1="0" y1="0" x2="0.3" y2="1">
      <stop offset="0%" stop-color="{a}"/>
      <stop offset="100%" stop-color="{b}"/>
    </linearGradient>''')
    o.append('''    <linearGradient id="ruleG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#4a4131"/>
      <stop offset="46%" stop-color="#8a7450"/>
      <stop offset="100%" stop-color="#241f18"/>
    </linearGradient>
    <linearGradient id="areaG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffb03a" stop-opacity="0.20"/>
      <stop offset="55%" stop-color="#ff8f3c" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="#ff8f3c" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="sweepG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffb03a" stop-opacity="0"/>
      <stop offset="45%" stop-color="#ffc86e" stop-opacity="0.10"/>
      <stop offset="55%" stop-color="#ffe4bc" stop-opacity="0.15"/>
      <stop offset="100%" stop-color="#ffb03a" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="reflG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffb03a" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#ffb03a" stop-opacity="0"/>
    </linearGradient>
    <pattern id="hatch" width="7" height="7" patternTransform="rotate(45)"
             patternUnits="userSpaceOnUse">
      <line x1="0" y1="0" x2="0" y2="7" stroke="#ffb03a" stroke-opacity="0.055" stroke-width="1"/>
    </pattern>
    <clipPath id="plotClip"><rect x="40" y="440" width="1064" height="280"/></clipPath>''')
    o.append("  </defs>")
    return "\n".join(o)


# ── header ────────────────────────────────────────────────────────────────
def head():
    o = []
    nd, nw = text_paths(FONT, "05", 46, 0.06)
    o.append(f'<g transform="translate(48,78)"><g>'
             f'<path d="{nd}" fill="url(#numG)"/>'
             f'<animateTransform attributeName="transform" type="translate" '
             f'values="0 0;0 -3;0 0;0 0" keyTimes="0;0.30;0.52;1" '
             f'dur="{T}s" repeatCount="indefinite"/></g></g>')

    x0 = 48 + nw + 24
    o.append(f'<rect x="{x0:.1f}" y="42" width="1.8" height="42" fill="{DN}" opacity="0.9">'
             f'<animate attributeName="height" values="42;42;0;0;42;42" '
             f'keyTimes="0;0.30;0.34;0.40;0.44;1" dur="{T}s" repeatCount="indefinite"/></rect>')

    tx = x0 + 22
    t, tw = flap_title("THE NEXUS EVENT", tx, 74, 15.5)
    o.append(t)

    rx0 = tx + tw + 26
    run = 1152 - rx0
    o.append(f'<line x1="{rx0:.1f}" y1="65" x2="1152" y2="65" stroke="url(#ruleG)" '
             f'stroke-width="1" stroke-dasharray="{run:.1f} {run:.1f}">'
             f'<animate attributeName="stroke-dashoffset" values="0;0;{run:.1f};{run:.1f};0;0" '
             f'keyTimes="0;0.36;0.42;0.46;0.52;1" dur="{T}s" repeatCount="indefinite"/></line>')
    o.append(f'<path d="M1158 60 l5 5 -5 5 -5 -5z" fill="{UP}">'
             f'<animate attributeName="opacity" values="0.3;1;0.3" keyTimes="0;0.5;1" '
             f'dur="2.2s" repeatCount="indefinite"/></path>')

    kk, kw = txt("CLOSING BELL", 48, 112, 10.5, UP, 0.34)
    o.append(kk)
    o.append(f'<rect x="{48 + kw + 16:.1f}" y="106" width="46" height="1.4" fill="{UP}" opacity="0.45">'
             f'<animate attributeName="width" values="46;46;0;0;46;46" '
             f'keyTimes="0;0.55;0.60;0.64;0.70;1" dur="{T}s" repeatCount="indefinite"/></rect>')

    o.append(f'<rect x="{1152 - 112}" y="88" width="112" height="19" rx="2" fill="none" '
             f'stroke="{FAINT}" stroke-width="1"/>')
    o.append(f'<circle cx="{1152 - 112 + 12}" cy="97.5" r="2.6" fill="{DN}">'
             f'<animate attributeName="opacity" values="0.12;1;0.12" keyTimes="0;0.5;1" '
             f'dur="1.3s" repeatCount="indefinite"/></circle>')
    lb, _w = txt("TAPE LIVE", 1152 - 112 + 22, 101, 9.5, DN, 0.22)
    o.append(lb)
    return "".join(o)


# ── thanks, then the quote ────────────────────────────────────────────────
def words():
    o = []
    o.append(f'<line x1="48" y1="150" x2="1152" y2="150" stroke="{FAINT}" stroke-width="1"/>')

    t, _w = txt("THANKS FOR TAKING A LOOK.", 48, 180, 13.5, BONE_D, 0.20)
    o.append(t)
    t, w = txt("FEEL FREE TO CONTACT.", 48, 234, 46, "url(#thanksG)", 0.01)
    o.append(t)
    o.append(f'<rect x="{48 + w + 20:.1f}" y="210" width="1.8" height="32" fill="{EMBER}" opacity="0.9">'
             f'<animate attributeName="opacity" values="0.9;0.15;0.9" keyTimes="0;0.5;1" '
             f'dur="1.6s" repeatCount="indefinite"/></rect>')

    # ── the quote ───────────────────────────────────────────────────────
    o.append(f'<line x1="48" y1="292" x2="1152" y2="292" stroke="{FAINT}" stroke-width="1"/>')
    v, _w = vlabel("ONE RULE · NO CLOSING PRICE", 32, 330, 8.5, DIM, 0.30)
    o.append(v)
    o.append(f'<rect x="58" y="318" width="2.6" height="96" fill="{GOLD}" opacity="0.32"/>')

    t, w1 = txt("DON'T WATCH THE CLOCK,", 100, 356, 40, BONE, 0.010)
    o.append(t)
    t, w2 = txt("DO WHAT IT DOES, KEEP MOVING.", 100, 406, 40, "url(#q2G)", 0.010)
    o.append(t)
    o.append(f'<line x1="100" y1="422" x2="{100 + w2:.1f}" y2="422" stroke="{EMBER}" '
             f'stroke-width="1.6" opacity="0.78" stroke-dasharray="{w2:.1f} {w2:.1f}">'
             f'<animate attributeName="stroke-dashoffset" values="{w2:.1f};{w2:.1f};0;0" '
             f'keyTimes="0;0.58;0.70;1" dur="{T}s" repeatCount="indefinite"/></line>')

    # a spark that runs the underline and lifts off
    o.append(f'<circle cy="422" r="2.4" fill="{UP_HI}">'
             f'<animate attributeName="cx" values="100;{100 + w2:.1f}" '
             f'keyTimes="0;0.70" dur="{T}s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0;0;1;1;0;0" '
             f'keyTimes="0;0.56;0.60;0.69;0.72;1" dur="{T}s" repeatCount="indefinite"/></circle>')
    return "".join(o)


def yearview():
    """A small twelve-month overview in the empty right field of the thanks
    band: the same data at a second time scale, so the plate has a horizon."""
    x0, y0, w, h = 872, 162, 280, 100
    mx = max(WEEKLY) or 1
    o = [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#080a10" opacity="0.55"/>',
         f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="{FAINT}" stroke-width="1"/>']

    # corner ticks
    for cx, cy, dx, dy in ((x0, y0, 1, 1), (x0 + w, y0, -1, 1),
                           (x0, y0 + h, 1, -1), (x0 + w, y0 + h, -1, -1)):
        o.append(f'<path d="M{cx} {cy + 7 * dy} V{cy} H{cx + 7 * dx}" fill="none" '
                 f'stroke="{DIM}" stroke-width="1"/>')

    pts = [(x0 + 10 + i * (w - 20) / (NWK - 1), y0 + h - 14 - (v / mx) * (h - 46))
           for i, v in enumerate(WEEKLY)]
    area = (f"M{pts[0][0]:.1f},{y0 + h - 16:.1f} " +
            " ".join(f"L{x:.1f},{y:.1f}" for x, y in pts) +
            f" L{pts[-1][0]:.1f},{y0 + h - 16:.1f} Z")
    o.append(f'<path d="{area}" fill="url(#areaG)" opacity="0.7"/>')
    o.append('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) +
             f'" fill="none" stroke="url(#upG)" stroke-width="1.6" stroke-linejoin="round"/>')

    # every week as a tick under the line
    for i, v in enumerate(WEEKLY):
        if v:
            x = x0 + 10 + i * (w - 20) / (NWK - 1)
            o.append(f'<rect x="{x - 1.2:.1f}" y="{y0 + h - 15:.1f}" width="2.4" height="4" '
                     f'fill="{UP}" opacity="0.7"/>')

    hx, hy = pts[-1]
    o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="2.8" fill="#fff3dd"/>')
    o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="2.8" fill="none" stroke="{UP_HI}" stroke-width="1">'
             f'<animate attributeName="r" values="2.8;9;2.8" keyTimes="0;0.5;1" dur="2.4s" '
             f'repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0.9;0;0.9" keyTimes="0;0.5;1" '
             f'dur="2.4s" repeatCount="indefinite"/></circle>')

    # quarter ticks along the floor
    for i in (0, NWK // 4, NWK // 2, 3 * NWK // 4):
        x = x0 + 10 + i * (w - 20) / (NWK - 1)
        o.append(f'<line x1="{x:.1f}" y1="{y0 + h - 11:.1f}" x2="{x:.1f}" y2="{y0 + h - 6:.1f}" '
                 f'stroke="{DIM}" stroke-width="1"/>')

    t, _w = txt("12-MONTH VIEW", x0 + 10, y0 + 15, 8.5, DIM, 0.26)
    o.append(t)
    t, tw = txt(f"{TOTAL} CONTRIBUTIONS", x0 + w - 10, y0 + 15, 8.5, MUTE, 0.24, anchor="end")
    o.append(t)
    return "".join(o)


# ── the market: his last 45 daily sessions ────────────────────────────────
def market():
    o = []
    o.append(f'<line x1="48" y1="{PTOP - 30}" x2="1152" y2="{PTOP - 30}" stroke="{FAINT}" stroke-width="1"/>')
    t, _w = txt("ONE CANDLE = ONE DAY · OPEN = YESTERDAY'S CLOSE · CLOSE = DAY'S CONTRIBUTIONS",
                PX0, PTOP - 38, 9, MUTE, 0.20)
    o.append(t)
    o.append(f'<line x1="{PX1 - 196}" y1="{PTOP - 42}" x2="{PX1 - 156}" y2="{PTOP - 42}" '
             f'stroke="#6b5d47" stroke-width="1.3" stroke-dasharray="5 4"/>')
    t, _w = txt("7-DAY MEAN", PX1 - 148, PTOP - 38, 9, MUTE, 0.22)
    o.append(t)

    # horizontal rails, traded span only
    xa0 = x_of(FIRST_ACTIVE) - PITCH / 2
    for v in (10, 20, 30, 40, 50):
        y = y_of(v)
        o.append(f'<line x1="{PX0}" y1="{y:.1f}" x2="{PX1}" y2="{y:.1f}" stroke="{FAINT}" '
                 f'stroke-width="1" opacity="0.9" stroke-dasharray="2 6"/>')
    o.append(f'<rect x="{xa0:.1f}" y="{PTOP}" width="{PX1 - xa0:.1f}" height="{PBASE - PTOP}" '
             f'fill="{UP}" opacity="0.03"/>')

    # ── the silences: every run of days without a session, hatched ────────
    runs, i = [], 0
    while i < SESS:
        if SESSIONS[i]["v"] == 0:
            j = i
            while j < SESS and SESSIONS[j]["v"] == 0:
                j += 1
            if j - i >= 4:
                runs.append((i, j))
            i = j
        else:
            i += 1

    for a_, b_ in runs:
        x0 = x_of(a_) - PITCH / 2
        x1 = x_of(b_ - 1) + PITCH / 2
        o.append(f'<rect x="{x0:.1f}" y="{PTOP}" width="{x1 - x0:.1f}" height="{PBASE - PTOP}" '
                 f'fill="url(#hatch)"/>')
        o.append(f'<line x1="{x0:.1f}" y1="{PTOP}" x2="{x0:.1f}" y2="{PBASE}" stroke="{FAINT}" '
                 f'stroke-width="1" opacity="0.7"/>')
        o.append(f'<line x1="{x1:.1f}" y1="{PTOP}" x2="{x1:.1f}" y2="{PBASE}" stroke="{FAINT}" '
                 f'stroke-width="1" opacity="0.7"/>')
        o.append(f'<rect x="{x0:.1f}" y="{y_of(0) - 1:.1f}" width="{x1 - x0:.1f}" height="1.4" '
                 f'fill="{FAINT}" opacity="0.9"/>')
        days = b_ - a_
        mid = (x0 + x1) / 2
        lab = f"{days} DAYS"
        t, tw = txt(lab, mid - 26, PBASE - 92, 11, "#6a6152", 0.18)
        o.append(t)
        t, _w = txt("NO SESSIONS", mid - 26, PBASE - 76, 8.5, "#4a463c", 0.26)
        o.append(t)

    # the drop line into the first session
    o.append(f'<line x1="{xa0:.1f}" y1="{PTOP}" x2="{xa0:.1f}" y2="{PBASE}" '
             f'stroke="{FAINT}" stroke-width="1" stroke-dasharray="3 5"/>')
    fy = PTOP + 16
    o.append(f'<rect x="{xa0 - 13}" y="{fy - 6}" width="5" height="5" fill="{UP}" opacity="0.9"/>')
    t, _w = txt("03 DEC · FIRST SESSION OF THE RUN", xa0 - 20, fy, 9, MUTE, 0.22, anchor="end")
    o.append(t)

    # ── candles ───────────────────────────────────────────────────────────
    prev = 0
    for i, sess in enumerate(SESSIONS):
        cx = x_of(i)
        op_, cl = prev, sess["v"]
        hi, lo = max(op_, cl), min(op_, cl)
        up = cl >= op_
        col = UP if up else DN
        live = cl > 0
        a_ = 0.95 if live else 0.32

        y0, y1 = y_of(op_), y_of(cl)
        bh = max(2.0, abs(y1 - y0))
        by = min(y0, y1)
        # wick: the day's full range, extended a touch so flat days still tick
        wy = min(by, y_of(hi)) - (2.5 if live else 0)
        wb = max(by + bh, y_of(lo)) + (2.5 if live else 0)
        o.append(f'<line x1="{cx:.1f}" y1="{wy:.1f}" x2="{cx:.1f}" y2="{wb:.1f}" '
                 f'stroke="{col}" stroke-width="1.3" opacity="{a_ * 0.7:.2f}"/>')
        o.append(f'<g transform="translate({cx:.1f},{PBASE})"><g>'
                 f'<rect x="{-BODYW / 2:.1f}" y="{by - PBASE:.1f}" width="{BODYW}" height="{bh:.1f}" '
                 f'fill="{col}" opacity="{a_:.2f}"/>'
                 f'<animateTransform attributeName="transform" type="scale" '
                 f'values="1 1;1 1;1 1.06;1 1;1 1" '
                 f'keyTimes="0;{k(0.25 + i * 0.030):.4f};{k(0.55 + i * 0.030):.4f};'
                 f'{k(0.95 + i * 0.030):.4f};1" dur="{T}s" repeatCount="indefinite"/>'
                 f'</g></g>')
        if live:
            o.append(f'<rect x="{cx - BODYW / 2:.1f}" y="{by - 2:.1f}" width="{BODYW}" '
                     f'height="1.8" fill="{UP_HI}" opacity="0.9"/>')
            # the moment the sweep reaches this candle, it prints
            tp = SWEEP0 + SWEEP_DUR * (cx / W)
            o.append(f'<rect x="{cx - BODYW / 2 - 2:.1f}" y="{by - 3:.1f}" '
                     f'width="{BODYW + 4}" height="{bh + 6:.1f}" fill="#fff6e2" opacity="0">'
                     f'<animate attributeName="opacity" values="0;0;0.75;0.75;0;0" '
                     f'keyTimes="0;{k(tp):.4f};{k(tp + 0.02):.4f};{k(tp + 0.10):.4f};'
                     f'{k(tp + 0.26):.4f};1" dur="{T}s" repeatCount="indefinite"/></rect>')
        prev = cl

    # ── the 7-day mean, the tape's spine ──────────────────────────────────
    ma = []
    for i in range(SESS):
        w = SESSIONS[max(0, i - 6):i + 1]
        ma.append((x_of(i), y_of(sum(x["v"] for x in w) / len(w))))
    mad = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in ma)
    plen = int(sum(math.hypot(ma[i + 1][0] - ma[i][0], ma[i + 1][1] - ma[i][1])
                   for i in range(len(ma) - 1))) + 4
    o.append(f'<path d="{mad}" fill="none" stroke="#7a6848" stroke-width="1.5" '
             f'stroke-linejoin="round" stroke-dasharray="{plen} {plen}" opacity="0.95">'
             f'<animate attributeName="stroke-dashoffset" values="{plen};{plen};0;0" '
             f'keyTimes="0;{k(SWEEP0 * 1.6):.4f};{k(SWEEP0 * 1.6 + 2.4):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/></path>')
    mx, my = ma[-1]
    o.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="2.4" fill="#9c8659" opacity="0">'
             f'<animate attributeName="opacity" values="0;0;1;1;0;0" '
             f'keyTimes="0;{k(SWEEP0 * 1.6):.4f};{k(SWEEP0 * 1.6 + 2.4):.4f};'
             f'{k(T - 1.4):.4f};{k(T - 1.0):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/></circle>')

    # ── date rails every seven sessions ───────────────────────────────────
    for i in range(0, SESS, 7):
        x = x_of(i) - PITCH / 2
        o.append(f'<line x1="{x:.1f}" y1="{PTOP}" x2="{x:.1f}" y2="{PBASE}" '
                 f'stroke="{FAINT}" stroke-width="1"/>')
        lab = SESSIONS[i]["d"].strftime("%d %b").lstrip("0").upper()
        t, _w = txt(lab, x + 5, PBASE + 22, 9.5, MUTE, 0.18)
        o.append(t)

    # ── peak + last close ─────────────────────────────────────────────────
    px, py = x_of(PI), y_of(PEAK)
    t, pw = txt(f"{PEAK} · BEST DAY", 0, 0, 10, UP, 0.16)
    o.append(f'<rect x="{px - pw - 40:.1f}" y="{py - 26:.1f}" width="{pw + 10:.1f}" height="15" fill="#07080d"/>')
    o.append(f'<g transform="translate({px - pw - 36:.1f},{py - 14:.1f})">{t}</g>')
    o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.6" fill="none" stroke="{UP}" stroke-width="1.2">'
             f'<animate attributeName="r" values="3.6;12;3.6" keyTimes="0;0.5;1" '
             f'dur="2.2s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0.9;0;0.9" keyTimes="0;0.5;1" '
             f'dur="2.2s" repeatCount="indefinite"/></circle>')
    o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.2" fill="{UP_HI}"/>')

    # a crown flare the instant the light reaches the best day
    tp = SWEEP0 + SWEEP_DUR * (px / W)
    rays = []
    for ang in (0, 45, 90, 135, 180, 225, 270, 315):
        a_ = math.radians(ang)
        x2_ = px + math.cos(a_) * 15
        y2_ = py + math.sin(a_) * 15
        rays.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{x2_:.1f}" y2="{y2_:.1f}" '
                    f'stroke="{UP_HI}" stroke-width="1.4"/>')
    o.append(f'<g opacity="0">' + "".join(rays) +
             f'<animate attributeName="opacity" values="0;0;1;0.0;0;0" '
             f'keyTimes="0;{k(tp):.4f};{k(tp + 0.03):.4f};{k(tp + 0.30):.4f};'
             f'{k(tp + 0.42):.4f};1" dur="{T}s" repeatCount="indefinite"/>'
             f'<animateTransform attributeName="transform" type="scale" '
             f'values="0.3;0.3;1.25;1.6;1.6" '
             f'keyTimes="0;{k(tp):.4f};{k(tp + 0.08):.4f};{k(tp + 0.30):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite" additive="sum"/></g>')

    ly = y_of(SESSIONS[-1]["v"])
    o.append(f'<rect x="{PX1 + 16}" y="{ly - 8:.1f}" width="52" height="16" fill="{UP}" opacity="0.95"/>')
    t, _w = txt(str(SESSIONS[-1]["v"]), PX1 + 42, ly + 4, 9, "#1a1206", 0.06, anchor="middle")
    o.append(t)
    o.append(f'<line x1="{PX1}" y1="{ly:.1f}" x2="{PX1 + 16}" y2="{ly:.1f}" stroke="{UP}" stroke-width="1"/>')

    # ── the live head ─────────────────────────────────────────────────────
    hx, hy = x_of(SESS - 1), ly
    o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="26" fill="url(#headGlow)">'
             f'<animate attributeName="r" values="22;32;22" keyTimes="0;0.5;1" '
             f'dur="2.8s" repeatCount="indefinite"/></circle>')
    o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="3.4" fill="#fff3dd"/>')
    o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="3.4" fill="none" stroke="{UP_HI}" '
             f'stroke-width="1.2"><animate attributeName="r" values="3.4;14;3.4" '
             f'keyTimes="0;0.5;1" dur="2.8s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0.9;0;0.9" keyTimes="0;0.5;1" '
             f'dur="2.8s" repeatCount="indefinite"/></circle>')

    # ── floor + light ─────────────────────────────────────────────────────
    o.append(f'<line x1="{PX0}" y1="{PBASE}" x2="{PX1}" y2="{PBASE}" stroke="{UP}" '
             f'stroke-width="1.3" opacity="0.55"/>')
    o.append(f'<g clip-path="url(#plotClip)">'
             f'<rect x="-170" y="{PTOP - 40}" width="170" height="{PBASE - PTOP + 90}" '
             f'fill="url(#sweepG)">'
             f'<animateTransform attributeName="transform" type="translate" '
             f'values="0 0;{W + 200} 0;{W + 200} 0" keyTimes="0;{k(SWEEP0 + SWEEP_DUR):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/></rect></g>')

    # ── sparks off the breakout ───────────────────────────────────────────
    for i, sx in enumerate((1036, 1058, 1078, 1096)):
        d0 = 0.3 + i * 0.72
        hgt = 30 + (i * 17) % 40
        o.append(f'<circle cx="{sx}" cy="{PBASE - 4}" r="{1.4 if i % 2 else 2.0}" fill="{UP_HI}" opacity="0">'
                 f'<animate attributeName="cy" values="{PBASE - 4};{PBASE - 4 - hgt}" '
                 f'keyTimes="0;1" dur="{3.0 + i * 0.25:.2f}s" begin="{d0:.2f}s" '
                 f'repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;0.9;0" keyTimes="0;0.35;1" '
                 f'dur="{3.0 + i * 0.25:.2f}s" begin="{d0:.2f}s" repeatCount="indefinite"/></circle>')
    return "".join(o)


# ── footer ────────────────────────────────────────────────────────────────
def footer():
    o = []
    o.append(f'<line x1="48" y1="690" x2="1152" y2="690" stroke="{FAINT}" stroke-width="1"/>')
    t, _w = txt("05 · END OF TAPE", 48, 706, 9, DIM, 0.30)
    o.append(t)
    t, _w = txt(f"{TOTAL} CONTRIBUTIONS · {STATS['active_days']} ACTIVE DAYS · "
                f"REFRESHED DAILY", 1152, 706, 9, DIM, 0.24, anchor="end")
    o.append(t)
    return "".join(o)


# ── the three clickable contact tiles ─────────────────────────────────────
ICONS = {
    "github": "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 "
              "0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 "
              "17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 "
              "1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 "
              "1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 "
              "3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 "
              "3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 "
              "1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12",
    "linkedin": "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 "
                "2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 "
                "4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 "
                "2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 "
                "13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 "
                "24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z",
    "email": "M24 5.457v13.909c0 .904-.732 1.636-1.636 1.636h-3.819V11.73L12 16.64l-6.545-4.91v9.273H1.636A1.636 "
             "1.636 0 0 1 0 19.366V5.457c0-2.023 2.309-3.178 3.927-1.964L5.455 4.64 12 9.548l6.545-4.91 "
             "1.528-1.145C21.69 2.28 24 3.434 24 5.457z",
}

TILE = {
    "github": dict(name="GITHUB", handle="@Sai-Hiren", tile="#eef1f5", glyph="#0a0c10",
                   accent="#cfd8e6"),
    "linkedin": dict(name="LINKEDIN", handle="sai-hiren-075669451", tile="#0a66c2", glyph="#ffffff",
                     accent="#5cb0ff"),
    "email": dict(name="EMAIL", handle="saihiren05@gmail.com", tile="#eef1f5", glyph="#ea4335",
                  accent="#ff9b8c"),
}


def tile_svg(key):
    c = TILE[key]
    w, h = 376, 92
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{c["name"]} · {c["handle"]}">',
        f'<title>{c["name"]} · {c["handle"]}</title>',
        '<defs>',
        '<linearGradient id="tg" x1="0" y1="0" x2="0.4" y2="1">'
        '<stop offset="0%" stop-color="#141821"/><stop offset="100%" stop-color="#080a10"/></linearGradient>',
        f'<linearGradient id="hair" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{c["accent"]}" stop-opacity="0.6"/>'
        f'<stop offset="60%" stop-color="{c["accent"]}" stop-opacity="0.10"/>'
        f'<stop offset="100%" stop-color="{c["accent"]}" stop-opacity="0.03"/></linearGradient>',
        '</defs>',
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="11" fill="url(#tg)" '
        f'stroke="#252a35" stroke-width="1"/>',
        f'<path d="M12 0.7 H{w - 12} A11 11 0 0 1 {w - 0.7} 12" fill="none" '
        f'stroke="url(#hair)" stroke-width="1.5"/>',
        f'<g transform="translate(20,20)">',
        f'<rect width="52" height="52" rx="13" fill="{c["tile"]}"/>',
        f'<g transform="translate(14,14)"><path d="{ICONS[key]}" fill="{c["glyph"]}"/></g>',
        f'</g>',
        txt(c["name"], 90, 43, 15, "#f2f4f8", 0.16)[0],
        txt(c["handle"], 90, 63, 11.5, "#8b93a3", 0.02)[0],
        f'<g transform="translate({w - 44},46)">'
        f'<path d="M0 0 h13 M9 -5 l5 5 -5 5" fill="none" stroke="{c["accent"]}" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<animateTransform attributeName="transform" type="translate" '
        f'values="0 0;4 -4;0 0;0 0" keyTimes="0;0.4;0.7;1" dur="3s" repeatCount="indefinite"/>'
        f'</g>',
        f'<circle cx="{w - 18}" cy="14" r="2" fill="{c["accent"]}">'
        f'<animate attributeName="opacity" values="1;0.15;1" keyTimes="0;0.5;1" '
        f'dur="2s" repeatCount="indefinite"/></circle>',
        '</svg>',
    ])


def write_tiles():
    import xml.etree.ElementTree as ET
    for key in ("github", "linkedin", "email"):
        svg = tile_svg(key)
        path = os.path.join(ASSETS, f"link-{key}.svg")
        open(path, "w").write(svg)
        ET.parse(path)
        print(f"  {os.path.basename(path):22s} {len(svg) / 1024:5.1f} KB  VALID")


# ── assemble ──────────────────────────────────────────────────────────────
DOC = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"
  role="img" aria-label="Section 05, The Nexus Event: thanks, a quote, and a market tape of real weekly contributions">
  <title>05 · THE NEXUS EVENT</title>
{defs()}
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#halo)"/>
  {head()}
  {words()}
  {yearview()}
  {market()}
  {footer()}
</svg>
'''

if __name__ == "__main__":
    out = os.path.join(ASSETS, "body-05.svg")
    open(out, "w").write(DOC)
    import xml.etree.ElementTree as ET
    ET.parse(out)
    print(f"wrote {len(DOC) / 1024:.1f} KB -> {out}  VALID  "
          f"{DOC.count('<animate')} animations  {DOC.count('<text')} <text>")
    write_tiles()
