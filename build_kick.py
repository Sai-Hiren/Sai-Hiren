#!/usr/bin/env python3
"""Builds assets/body-04.svg -- section 04, THE KICK.

Real artwork only: the gauntlet (white background knocked out to alpha) and the
Doom portrait (shot on black, feathered so no plate edge shows).

ONE hue (violet) with ONE accent (emerald). The emerald exists only while Doom
holds the frame -- it is the "restored" state, not decoration.

20 s loop. Every beat below is written in SECONDS and divided by T, so retiming
is a one-line change and cannot drift:

     0.0 -  3.0   gauntlet holds, all data violet and solid
     2.4 -  3.0   charge builds at the fingertips
     3.0          snap: white core, lens streak, shockwaves, dust
     3.1 -  4.9   collapse line runs left -> right; cells spark and crumble
     3.3 -  4.1   Doom rises out of green: flash, beam, floor ring, scan
     4.5 -  6.1   restore line runs left -> right; cells grow back emerald
     5.4          numbers return
     4.1 - 19.2   Doom holds the frame  (13.1 s)
    19.3          emerald drains, violet returns
    19.7 - 19.9   gauntlet returns

Frame zero is always the full panel: violet data + gauntlet.
"""
import os, sys, json, base64, math, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.normpath(os.path.join(HERE, "..", "assets"))
from textpaths import text_paths

STATS = json.load(open(os.path.join(HERE, "stats.json")))
DAYS = STATS["days"]
# the calendar's own first day, so the month ticks land where GitHub puts them
START = datetime.date.fromisoformat(STATS.get("start") or "2025-12-07")

WEEKS = 53
W, H = 1200, 552
T = 20.0

FONT = os.path.join(HERE, "fonts", "archivo-black-latin-400-normal.woff")

VIOLET = "#a78bfa"
VIOLET_D = "#7c5cf0"
INK = "#f4f0ff"
MUTE = "#9a93b8"
HAIR = "#2c2446"
EMER = "#34d399"
EMER_HI = "#6ee7b7"
GOLD = "#f2c94c"

# ── the two real assets, inlined ───────────────────────────────────────────
def b64(name):
    with open(os.path.join(HERE, name), "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()

GAUNTLET = b64("gauntlet.png")
DOOM = b64("doom.png")

# ── the clock: seconds, never fractions ────────────────────────────────────
def k(sec):
    return min(0.9995, max(0.0, sec / T))

S_SNAP = 3.00
S_DOOM0 = 3.33
S_LAND = 4.08          # Doom standing
S_LIT = 4.53           # restore wave starts
S_DATA = 5.40          # numbers return
S_HOLD = 19.20         # Doom begins to withdraw
S_BACK = 19.36         # emerald drains

K_SNAP = k(S_SNAP)
K_DOOM0 = k(S_DOOM0)
K_UP = k(S_LAND)
K_LIT = k(S_LIT)
K_DATA = k(S_DATA)
K_HOLD = k(S_HOLD)
K_BACK = k(S_BACK)

# wave travel times (seconds across the whole grid)
COLLAPSE_SPAN = 1.70
RESTORE_SPAN = 1.55
DRAIN_SPAN = 0.32

# ── layout ─────────────────────────────────────────────────────────────────
GX, GY = 88, 406                # grid origin (gutter on the left, ticks above)
CELL, CGAP = 12, 2
GRID_W = WEEKS * (CELL + CGAP) - CGAP
GRID_H = 7 * (CELL + CGAP)
GBX, GBY = 916, 92              # gauntlet box
GBW, GBH = 232, 428
SNAPX, SNAPY = 1005, 120        # the fingertip
DX, DY = 862, 196               # doom box
DSZ = 276
LEG_X, LEG_Y = 56, 524
OUTLINE = "#2c2350"


def heat(n, mx):
    if n <= 0:
        return "#1b1533"
    f = n / mx
    if f <= 0.25:
        return "#372a68"
    if f <= 0.5:
        return "#523aa6"
    if f <= 0.75:
        return "#7a56dd"
    return VIOLET


def eheat(n, mx):
    if n <= 0:
        return "#123029"
    f = n / mx
    if f <= 0.25:
        return "#1b5c41"
    if f <= 0.5:
        return "#218a5b"
    if f <= 0.75:
        return "#2cb87c"
    return EMER_HI


def word(text, x, y, size, fill, t0=-1, reveal=0.030, drop=9, spacing=0.10):
    """Per-letter paths. `reveal` and `t0` are in seconds."""
    d, w = text_paths(FONT, text, size, spacing)
    if t0 < 0:
        return f'<g transform="translate({x},{y})"><path d="{d}" fill="{fill}"/></g>', w
    out, cx, t = [], 0.0, t0
    for ch in text:
        if ch == " ":
            cx += size * (0.30 + spacing)
            continue
        gd, gw = text_paths(FONT, ch, size, spacing)
        a, b = k(t), k(t + reveal)
        out.append(
            f'<g transform="translate({x + cx:.1f},{y})">'
            f'<g><animateTransform attributeName="transform" type="translate" '
            f'values="0 {drop};0 {drop};0 0;0 0" '
            f'keyTimes="0;{a:.4f};{b:.4f};1" dur="{T}s" repeatCount="indefinite"/>'
            f'<path d="{gd}" fill="{fill}"/></g></g>')
        cx += gw
        t = t + reveal + 0.055
    return "".join(out), cx


def label(text, x, y, size=14, fill=INK, track=0.11, anchor=None):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
            f'fill="{fill}" letter-spacing="{size * track:.2f}"'
            + (f' text-anchor="{anchor}"' if anchor else "") + f'>{text}</text>')


GATE = (f'<animate attributeName="opacity" values="1;1;0;0;1;1" '
        f'keyTimes="0;{K_SNAP + 0.002:.4f};{K_DOOM0:.4f};'
        f'{K_DATA:.4f};{k(S_DATA + 0.16):.4f};1" dur="{T}s" '
        f'repeatCount="indefinite"/>')


# ── header ─────────────────────────────────────────────────────────────────
def head():
    o = []
    d, w = text_paths(FONT, "04", 50, 0.06)
    o.append(f'<g transform="translate(56,80)"><path d="{d}" fill="url(#numG)"/></g>')
    o.append(f'<rect x="{56 + w + 20:.1f}" y="36" width="2.4" height="46" '
             f'fill="{VIOLET}" opacity="0.7"/>')
    t, tw = word("THE KICK", 56 + w + 42, 78, 26, INK, t0=0.10, reveal=0.15, drop=11)
    o.append(t)
    o.append(label(f"VERIFIED  {STATS['verified']}", 56, 114, 14, VIOLET, 0.10))
    o.append(label(f"{STATS['public_repos']} REPOS  ·  {STATS['stars']} STARS",
                   318, 114, 14, MUTE, 0.10))
    o.append(f'<line x1="56" y1="132" x2="900" y2="132" stroke="{HAIR}" stroke-width="1"/>')
    return "".join(o)


# ── data block ─────────────────────────────────────────────────────────────
def stats_block():
    o = []
    items = [
        (STATS["total_contributions"], "CONTRIBUTIONS", "last 12 months"),
        (STATS["total_commits"], "COMMITS", f"{STATS['public_repos']} public repos"),
        (STATS["followers"], "FOLLOWERS", f"{STATS['stars']} stars"),
    ]
    for i, (v, lab, sub) in enumerate(items):
        x = 56 + i * 272
        d, w = text_paths(FONT, str(v), 66, 0.04)
        o.append(f'<g opacity="1">{GATE}'
                 f'<g transform="translate({x},226)"><path d="{d}" fill="url(#numG)"/></g>'
                 f'</g>')
        o.append(f'<g opacity="1">{GATE}'
                 + label(lab, x, 256, 17, INK, 0.09)
                 + label(sub, x, 277, 13, MUTE, 0.06)
                 + f'<rect x="{x}" y="290" width="204" height="2" fill="{VIOLET}" '
                   f'opacity="0.24"/></g>')

    chips = [(STATS["current_streak"], "DAY STREAK"),
             (STATS["longest_streak"], "LONGEST"),
             (STATS["active_days"], "ACTIVE DAYS"),
             (STATS["total_prs"], "PULL REQS")]
    y = 342
    for i, (v, lab) in enumerate(chips):
        x = 56 + i * 168
        d, w = text_paths(FONT, str(v), 44, 0.04)
        o.append(f'<g opacity="1">{GATE}'
                 f'<g transform="translate({x},{y})"><path d="{d}" fill="{INK}"/></g>'
                 + label(lab, x, y + 26, 14, MUTE, 0.10) + f'</g>')
        if i < len(chips) - 1:
            o.append(f'<g opacity="1">{GATE}'
                     f'<rect x="{x + 140}" y="{y - 36}" width="1.4" height="62" '
                     f'fill="{HAIR}"/></g>')
    # the live streak dot
    o.append(f'<g opacity="1">{GATE}'
             f'<circle cx="{56 + 96}" cy="{y - 40}" r="4.6" fill="{VIOLET}">'
             f'<animate attributeName="opacity" values="0.25;1;0.25" '
             f'keyTimes="0;0.5;1" dur="1.7s" repeatCount="indefinite"/></circle></g>')
    return "".join(o)


# ── calendar furniture ─────────────────────────────────────────────────────
def calendar():
    """Month ticks and weekday gutter, placed where GitHub places them: a tick
    only where a month genuinely begins, three day labels down the left."""
    o = []
    prev = None
    for wk in range(WEEKS):
        if wk * 7 >= len(DAYS):
            break
        d = START + datetime.timedelta(days=wk * 7)
        if d.month != prev:
            if wk < WEEKS - 3:          # a tick in the last columns would clip
                o.append(f'<text x="{GX + wk * (CELL + CGAP)}" y="{GY - 10}" '
                         f'font-family="{FONT}" font-size="15" fill="{MUTE}" '
                         f'letter-spacing="0.6">{d.strftime("%b").upper()}</text>')
            prev = d.month
    for dy, lab in ((1, "MON"), (3, "WED"), (5, "FRI")):
        o.append(f'<text x="{GX - 14}" y="{GY + dy * (CELL + CGAP) + CELL - 1}" '
                 f'font-family="{FONT}" font-size="13" fill="{MUTE}" '
                 f'letter-spacing="0.4" text-anchor="end">{lab}</text>')
    return "".join(o)


# ── contribution grid ──────────────────────────────────────────────────────
def grid():
    """The data is what gets dusted and revived. Each cell shrinks to nothing
    with a gold spark as the collapse wave passes, then grows back emerald
    behind the restore wave. Scaling is about each cell's own centre, so the
    wave reads as matter coming apart rather than a fade."""
    mx = max(DAYS) or 1
    out = []
    for i, n in enumerate(DAYS):
        wk, dy = divmod(i, 7)
        if wk >= WEEKS:
            break
        x = GX + wk * (CELL + CGAP)
        y = GY + dy * (CELL + CGAP)
        c = heat(n, mx)
        e = eheat(n, mx)
        base_o = 1 if n else 0.9
        frac = wk / (WEEKS - 1)

        s_out = S_SNAP + 0.15 + frac * COLLAPSE_SPAN + dy * 0.020
        s_spark = s_out + 0.05
        s_dead = s_out + 0.18
        s_lit = S_LIT + frac * RESTORE_SPAN + dy * 0.014
        s_lit2 = s_lit + 0.16
        s_over = s_lit2 + 0.10
        s_back = S_BACK + (1 - frac) * DRAIN_SPAN
        s_back2 = s_back + 0.12

        out.append(
            f'<g transform="translate({x + CELL / 2:.1f},{y + CELL / 2:.1f})"><g>'
            f'<animateTransform attributeName="transform" type="scale" '
            f'values="1 1;1 1;1.18 1.18;0.12 0.12;0.12 0.12;1.1 1.1;1 1;1 1" '
            f'keyTimes="0;{k(s_out):.4f};{k(s_spark):.4f};{k(s_dead):.4f};'
            f'{k(s_lit):.4f};{k(s_lit2):.4f};{k(s_over):.4f};1" dur="{T}s" '
            f'repeatCount="indefinite"/>'
            f'<rect x="{-CELL / 2}" y="{-CELL / 2}" width="{CELL}" height="{CELL}" '
            f'rx="2.5" fill="{c}" stroke="{OUTLINE if not n else "none"}" '
            f'stroke-width="0.8">'
            f'<animate attributeName="fill" '
            f'values="{c};{c};#ffe9a8;{e};{e};{c};{c}" '
            f'keyTimes="0;{k(s_out):.4f};{k(s_spark):.4f};{k(s_dead):.4f};'
            f'{k(s_back):.4f};{k(s_back2):.4f};1" dur="{T}s" '
            f'repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" '
            f'values="{base_o};{base_o};1;0.05;0.05;{base_o};{base_o}" '
            f'keyTimes="0;{k(s_out):.4f};{k(s_spark):.4f};{k(s_dead):.4f};'
            f'{k(s_lit):.4f};{k(s_lit2):.4f};1" dur="{T}s" '
            f'repeatCount="indefinite"/>'
            f'</rect></g></g>')
    return "".join(out)


def sweeps():
    """Two travelling lines: gold where the data collapses, emerald where it is
    restored. They are what makes the wave read as a single event."""
    o = []
    a0 = S_SNAP + 0.15
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;1;0.9;0;0" keyTimes="0;{k(a0 - 0.06):.4f};'
             f'{k(a0):.4f};{k(a0 + COLLAPSE_SPAN - 0.06):.4f};'
             f'{k(a0 + COLLAPSE_SPAN):.4f};1" dur="{T}s" repeatCount="indefinite"/>'
             f'<rect x="0" y="{GY - 10}" width="4" height="{GRID_H + 20}" '
             f'fill="url(#edgeG)">'
             f'<animateTransform attributeName="transform" type="translate" '
             f'values="0 0;0 0;{GRID_W:.0f} 0;{GRID_W:.0f} 0" '
             f'keyTimes="0;{k(a0):.4f};{k(a0 + COLLAPSE_SPAN):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/></rect></g>')
    b0 = S_LIT
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;1;0.9;0;0" keyTimes="0;{k(b0 - 0.06):.4f};'
             f'{k(b0):.4f};{k(b0 + RESTORE_SPAN - 0.06):.4f};'
             f'{k(b0 + RESTORE_SPAN):.4f};1" dur="{T}s" repeatCount="indefinite"/>'
             f'<rect x="0" y="{GY - 10}" width="4" height="{GRID_H + 20}" '
             f'fill="url(#edgeE)">'
             f'<animateTransform attributeName="transform" type="translate" '
             f'values="0 0;0 0;{GRID_W:.0f} 0;{GRID_W:.0f} 0" '
             f'keyTimes="0;{k(b0):.4f};{k(b0 + RESTORE_SPAN):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/></rect></g>')
    # a slow emerald shimmer while Doom holds the grid
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.55;0.35;0.55;0;0" keyTimes="0;{k(6.4):.4f};'
             f'{k(6.9):.4f};{k(9.5):.4f};{k(12.0):.4f};{k(14.4):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/>'
             f'<rect x="0" y="{GY - 6}" width="170" height="{GRID_H + 12}" '
             f'fill="url(#sweepG)">'
             f'<animateTransform attributeName="transform" type="translate" '
             f'values="{GX - 170} 0;{GX + GRID_W} 0" keyTimes="0;1" dur="3.4s" '
             f'begin="6.9s" repeatCount="1"/></rect></g>')
    return "".join(o)


def legends():
    """One legend under the grid. It swaps state with the panel: violet before
    the snap, emerald while Doom holds."""
    o = []
    ramp = [heat(1, 4), heat(2, 4), heat(3, 4), heat(4, 4)]
    ramp_e = [eheat(1, 4), eheat(2, 4), eheat(3, 4), eheat(4, 4)]
    y, ox = LEG_Y, LEG_X
    fade_a = (f'<animate attributeName="opacity" values="1;1;0;0;1;1" '
              f'keyTimes="0;{K_SNAP + 0.002:.4f};{K_DOOM0 - 0.004:.4f};'
              f'{K_BACK + 0.006:.4f};{K_BACK + 0.020:.4f};1" dur="{T}s" '
              f'repeatCount="indefinite"/>')
    fade_b = (f'<animate attributeName="opacity" values="0;0;1;1;0;0" '
              f'keyTimes="0;{K_LIT - 0.005:.4f};{K_LIT + 0.014:.4f};'
              f'{K_HOLD - 0.004:.4f};{K_BACK + 0.004:.4f};1" dur="{T}s" '
              f'repeatCount="indefinite"/>')

    o.append(f'<g opacity="1">{fade_a}')
    for i, c in enumerate(ramp):
        o.append(f'<rect x="{ox + i * 17}" y="{y - 12}" width="13" height="13" '
                 f'rx="3" fill="{c}"/>')
    o.append(label("BEFORE THE SNAP", ox + 84, y, 15, VIOLET, 0.10))
    o.append(label("·", ox + 272, y, 15, MUTE, 0.10))
    o.append(label("EVERY CELL IS ONE DAY", ox + 292, y, 15, MUTE, 0.10))
    o.append('</g>')

    o.append(f'<g opacity="0">{fade_b}')
    for i, c in enumerate(ramp_e):
        o.append(f'<rect x="{ox + i * 17}" y="{y - 12}" width="13" height="13" '
                 f'rx="3" fill="{c}"/>')
    o.append(label("AFTER DOOM", ox + 84, y, 15, EMER_HI, 0.10))
    o.append(label("·", ox + 220, y, 15, MUTE, 0.10))
    o.append(label("DATA RESTORED", ox + 240, y, 15, MUTE, 0.10))
    o.append('</g>')
    return "".join(o)


# ── the gauntlet ───────────────────────────────────────────────────────────
def gauntlet():
    cx = GBX + GBW / 2
    o = [f'<g opacity="1">'
         f'<animate attributeName="opacity" values="1;1;0.6;0;0;0;1;1" '
         f'keyTimes="0;{k(S_SNAP + 0.16):.4f};{k(S_SNAP + 0.22):.4f};'
         f'{k(S_SNAP + 0.45):.4f};{k(19.62):.4f};{k(19.70):.4f};'
         f'{k(19.86):.4f};1" dur="{T}s" repeatCount="indefinite"/>']
    # violet ground glow, breathing
    o.append(f'<ellipse cx="{cx}" cy="{GBY + GBH - 12}" rx="112" ry="20" fill="{VIOLET}" '
             f'opacity="0.10"><animate attributeName="opacity" values="0.06;0.15;0.06" '
             f'keyTimes="0;0.5;1" dur="4.6s" repeatCount="indefinite"/></ellipse>')
    # slow hover drift, then the snap motion
    o.append(f'<g><animateTransform attributeName="transform" type="translate" '
             f'values="0 0;2 -7;0 0;-2 -5;0 0" keyTimes="0;0.25;0.5;0.75;1" '
             f'dur="11s" repeatCount="indefinite"/>')
    # charge: draw back, then lunge past the fingertips
    o.append(f'<g><animateTransform attributeName="transform" type="translate" '
             f'values="0 0;0 0;6 10;-16 -24;-9 -30;-2 -8;0 0;0 0" '
             f'keyTimes="0;{k(S_SNAP - 0.22):.4f};{k(S_SNAP - 0.09):.4f};'
             f'{k(S_SNAP + 0.03):.4f};{k(S_SNAP + 0.18):.4f};'
             f'{k(S_SNAP + 0.39):.4f};{k(S_SNAP + 0.66):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>')
    # two ghost copies read as the lunge being fast rather than floaty
    for kk, (gx, gy, op) in enumerate([(-10, -16, 0.22), (-20, -30, 0.10)]):
        o.append(f'<use href="#gImg" opacity="0">'
                 f'<animate attributeName="opacity" '
                 f'values="0;0;{op};0;0" keyTimes="0;{k(S_SNAP - 0.06):.4f};'
                 f'{k(S_SNAP + 0.03):.4f};{k(S_SNAP + 0.39):.4f};1" '
                 f'dur="{T}s" repeatCount="indefinite"/>'
                 f'<animateTransform attributeName="transform" type="translate" '
                 f'values="{gx} {gy};{gx} {gy}" keyTimes="0;1" dur="1s" '
                 f'repeatCount="indefinite"/></use>')
    o.append('<use href="#gImg"/>')
    o.append('</g></g></g>')
    o.append(snap_fx())
    return "".join(o)


def snap_fx():
    """The snap. Not a sparkle: a charge that builds, a white-hot core, a lens
    streak across the panel, two shockwaves and dust thrown off the fingers."""
    o = []
    cx, cy = SNAPX, SNAPY
    s = S_SNAP

    # 1. the charge, building for ~0.6 s before release
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0.25;0.95;0;0" keyTimes="0;{k(s - 0.62):.4f};'
             f'{k(s - 0.10):.4f};{k(s + 0.06):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<circle cx="{cx}" cy="{cy}" r="8" fill="url(#chargeG)">'
             f'<animate attributeName="r" values="8;34" keyTimes="0;1" '
             f'dur="0.60s" begin="{s - 0.60:.2f}s" repeatCount="1"/></circle></g>')

    # 2. white-hot core
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;1;1;0;0" keyTimes="0;{k(s + 0.02):.4f};'
             f'{k(s + 0.07):.4f};{k(s + 0.16):.4f};{k(s + 0.34):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/>'
             f'<circle cx="{cx}" cy="{cy}" r="40" fill="url(#coreG)"/></g>')

    # 3. lens streak: horizontal through the point, then a short vertical
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.85;0.5;0;0" keyTimes="0;{k(s + 0.03):.4f};'
             f'{k(s + 0.08):.4f};{k(s + 0.14):.4f};{k(s + 0.46):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/>'
             f'<rect x="{cx - 470}" y="{cy - 1.4}" width="940" height="2.8" '
             f'fill="url(#streakG)"/>'
             f'<rect x="{cx - 2}" y="{cy - 96}" width="4" height="192" '
             f'fill="url(#streakV)"/></g>')

    # 4. gold wavefront
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.95;0;0" keyTimes="0;{k(s + 0.05):.4f};'
             f'{k(s + 0.11):.4f};{k(s + 0.72):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<circle cx="{cx}" cy="{cy}" r="0" fill="none" stroke="{GOLD}" '
             f'stroke-width="3.4"><animate attributeName="r" values="0;380" '
             f'keyTimes="0;1" dur="1.15s" begin="{s:.2f}s" repeatCount="1"/>'
             f'</circle></g>')

    # 5. violet pressure ring
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.55;0;0" keyTimes="0;{k(s + 0.11):.4f};'
             f'{k(s + 0.16):.4f};{k(s + 0.95):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<circle cx="{cx}" cy="{cy}" r="0" fill="none" stroke="{VIOLET}" '
             f'stroke-width="1.5"><animate attributeName="r" values="0;470" '
             f'keyTimes="0;1" dur="1.55s" begin="{s + 0.06:.2f}s" '
             f'repeatCount="1"/></circle></g>')

    # 6. whole-panel flash
    o.append(f'<rect width="{W}" height="{H}" fill="#c9b6ff" opacity="0">'
             f'<animate attributeName="opacity" values="0;0;0.11;0;0" '
             f'keyTimes="0;{k(s + 0.03):.4f};{k(s + 0.07):.4f};'
             f'{k(s + 0.22):.4f};1" dur="{T}s" repeatCount="indefinite"/></rect>')

    # 7. dust thrown off the fingers
    for j in range(40):
        a = (j / 40) * math.tau + 0.35
        r = 90 + (j * 37 % 15) * 15
        dx, dyy = math.cos(a) * r, math.sin(a) * r * 0.62 - 20
        b = s + 0.05 + (j % 7) * 0.024
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{1.2 + (j % 4) * 0.75:.1f}" '
                 f'fill="{GOLD if j % 5 == 0 else VIOLET}" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0;0.95;0;0" '
                 f'keyTimes="0;{k(b):.4f};{k(b + 0.03):.4f};{k(b + 0.38):.4f};1" '
                 f'dur="{T}s" repeatCount="indefinite"/>'
                 f'<animateTransform attributeName="transform" type="translate" '
                 f'values="0 0;0 0;{dx * 0.12:.1f} {dyy * 0.12:.1f};'
                 f'{dx:.1f} {dyy:.1f};{dx:.1f} {dyy:.1f}" '
                 f'keyTimes="0;{k(b):.4f};{k(b + 0.05):.4f};{k(b + 0.38):.4f};1" '
                 f'dur="{T}s" repeatCount="indefinite"/></circle>')
    return "".join(o)


# ── Doom ───────────────────────────────────────────────────────────────────
def doom():
    cx = DX + DSZ / 2
    s, land = S_DOOM0, S_LAND
    o = []
    o.append(f'<g opacity="0">'
             f'<animate attributeName="opacity" values="0;0;1;1;0;0" '
             f'keyTimes="0;{k(s):.4f};{k(s + 0.09):.4f};{k(S_HOLD):.4f};'
             f'{k(S_HOLD + 0.18):.4f};1" dur="{T}s" repeatCount="indefinite"/>')

    # 1. panel-wide shockwave the moment he lands
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.5;0;0" keyTimes="0;{k(land - 0.14):.4f};'
             f'{k(land):.4f};{k(land + 0.56):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<circle cx="{cx:.0f}" cy="{DY + DSZ * 0.55:.0f}" r="10" fill="none" '
             f'stroke="{EMER_HI}" stroke-width="1.6">'
             f'<animate attributeName="r" values="10;900" keyTimes="0;1" '
             f'dur="1.6s" begin="{land:.2f}s" repeatCount="1"/></circle></g>')

    # 1b. the arrival itself: an emerald flash across the whole panel
    o.append(f'<rect width="{W}" height="{H}" fill="{EMER_HI}" opacity="0">'
             f'<animate attributeName="opacity" values="0;0;0.13;0;0" '
             f'keyTimes="0;{k(land - 0.07):.4f};{k(land):.4f};'
             f'{k(land + 0.16):.4f};1" dur="{T}s" repeatCount="indefinite"/></rect>')

    # 1c. landing streak: the same lens-flare language as the snap, in green
    by = DY + DSZ * 0.58
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.8;0.4;0;0" keyTimes="0;{k(land - 0.05):.4f};'
             f'{k(land):.4f};{k(land + 0.12):.4f};{k(land + 0.52):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/>'
             f'<rect x="{cx - 460:.0f}" y="{by - 1.3:.0f}" width="920" height="2.6" '
             f'fill="url(#streakE)"/>'
             f'<rect x="{cx - 2:.0f}" y="{by - 120:.0f}" width="4" height="240" '
             f'fill="url(#streakEV)"/></g>')

    # 2. the beam: a tapered column of green light behind him
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.25;0.55;0.34;0.5;0;0" keyTimes="0;{k(s):.4f};'
             f'{k(s + 0.24):.4f};{k(land):.4f};{k(land + 1.2):.4f};'
             f'{k(S_HOLD - 0.24):.4f};{k(S_HOLD + 0.24):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/>'
             f'<path d="M{cx - 26:.0f} {DY + 20:.0f} L{cx + 26:.0f} {DY + 20:.0f} '
             f'L{cx + 128:.0f} {H - 60:.0f} L{cx - 128:.0f} {H - 60:.0f} Z" '
             f'fill="url(#beamG)"/></g>')

    # 3. floor ring at his feet
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.8;0.4;0.8;0;0" keyTimes="0;{k(land - 0.07):.4f};'
             f'{k(land + 0.05):.4f};{k(land + 0.72):.4f};'
             f'{k(S_HOLD - 0.24):.4f};{k(S_HOLD + 0.24):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<ellipse cx="{cx:.0f}" cy="{DY + DSZ - 10:.0f}" rx="0" ry="0" '
             f'fill="none" stroke="{EMER}" stroke-width="2">'
             f'<animate attributeName="rx" values="0;148" keyTimes="0;1" dur="1.2s" '
             f'begin="{land:.2f}s" repeatCount="1"/>'
             f'<animate attributeName="ry" values="0;30" keyTimes="0;1" dur="1.2s" '
             f'begin="{land:.2f}s" repeatCount="1"/></ellipse>'
             f'<ellipse cx="{cx:.0f}" cy="{DY + DSZ - 10:.0f}" rx="112" ry="22" '
             f'fill="url(#floorG)"/></g>')

    # 4. aura, breathing
    o.append(f'<ellipse cx="{cx:.0f}" cy="{DY + DSZ * 0.52:.0f}" rx="204" ry="196" '
             f'fill="url(#auraG)"><animate attributeName="rx" values="194;220;194" '
             f'keyTimes="0;0.5;1" dur="4.4s" repeatCount="indefinite"/>'
             f'<animate attributeName="ry" values="184;206;184" keyTimes="0;0.5;1" '
             f'dur="5.2s" repeatCount="indefinite"/></ellipse>')

    # 5. the portrait, rising with a settle
    o.append(f'<g><animateTransform attributeName="transform" type="translate" '
             f'values="0 84;0 84;0 -12;0 0;0 0;0 84;0 84" '
             f'keyTimes="0;{k(s):.4f};{k(land - 0.18):.4f};{k(land + 0.24):.4f};'
             f'{k(S_HOLD):.4f};{k(S_HOLD + 0.18):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<use href="#dImg"/>'
             f'<ellipse cx="{cx:.0f}" cy="{DY + DSZ * 0.34:.0f}" '
             f'rx="{DSZ * 0.30:.0f}" ry="{DSZ * 0.26:.0f}" fill="url(#washHi)"/>'
             f'<ellipse cx="{cx:.0f}" cy="{DY + DSZ * 0.62:.0f}" '
             f'rx="{DSZ * 0.40:.0f}" ry="{DSZ * 0.34:.0f}" fill="url(#washLo)"/></g>')

    # 6. activation scan down the hood
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.95;0;0" keyTimes="0;{k(land - 0.05):.4f};'
             f'{k(land + 0.05):.4f};{k(land + 0.46):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<ellipse cx="{cx:.0f}" cy="0" rx="{DSZ * 0.46:.0f}" ry="15" '
             f'fill="url(#scanG)">'
             f'<animateTransform attributeName="transform" type="translate" '
             f'values="0 {DY + 16};0 {DY + DSZ - 18}" keyTimes="0;1" dur="0.85s" '
             f'begin="{land + 0.05:.2f}s" repeatCount="1"/></ellipse></g>')

    # 7. emerald motes rising out of the floor for as long as he holds
    for j, (ox, oy) in enumerate([(38, 244), (100, 258), (176, 240), (226, 252),
                                  (62, 222), (146, 216)]):
        bx, by2 = DX + ox, DY + oy
        b = land + 0.15 + j * 0.06
        o.append(f'<circle cx="{bx}" cy="{by2}" r="{1.7 + (j % 3) * 0.5:.1f}" '
                 f'fill="{EMER_HI}" opacity="0">'
                 f'<animate attributeName="opacity" '
                 f'values="0;0;0.9;0.6;0.9;0;0" '
                 f'keyTimes="0;{k(b):.4f};{k(b + 0.18):.4f};'
                 f'{k(S_HOLD - 0.9):.4f};{k(S_HOLD - 0.45):.4f};'
                 f'{k(S_HOLD):.4f};1" dur="{T}s" repeatCount="indefinite"/>'
                 f'<animateTransform attributeName="transform" type="translate" '
                 f'values="0 0;0 0;0 -20;0 -76;0 -114;0 -142;0 -142" '
                 f'keyTimes="0;{k(b):.4f};{k(b + 0.6):.4f};'
                 f'{k(S_HOLD - 0.9):.4f};{k(S_HOLD - 0.45):.4f};'
                 f'{k(S_HOLD):.4f};1" dur="{T}s" repeatCount="indefinite"/></circle>')
    o.append('</g>')
    return "".join(o)


DOC = f'''<svg xmlns="http://www.w3.org/2000/svg"
  viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"
  aria-label="Section 04, The Kick: {STATS['total_contributions']} contributions, {STATS['total_commits']} commits, {STATS['current_streak']} day streak">
  <title>04 \u00b7 THE KICK</title>
  <defs>
    <linearGradient id="bgK" x1="0" y1="0" x2="0.6" y2="1">
      <stop offset="0%" stop-color="#150f26"/>
      <stop offset="55%" stop-color="#0e0a1a"/>
      <stop offset="100%" stop-color="#080610"/>
    </linearGradient>
    <linearGradient id="numG" x1="0" y1="0" x2="0.25" y2="1">
      <stop offset="0%" stop-color="#f4efff"/>
      <stop offset="52%" stop-color="#c2acff"/>
      <stop offset="100%" stop-color="{VIOLET_D}"/>
    </linearGradient>
    <radialGradient id="coreG" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#fffdf4" stop-opacity="1"/>
      <stop offset="24%" stop-color="{GOLD}" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="chargeG" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#fffdf4" stop-opacity="0.95"/>
      <stop offset="34%" stop-color="{GOLD}" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="streakG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{GOLD}" stop-opacity="0"/>
      <stop offset="42%" stop-color="#fff8e2" stop-opacity="0.5"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.95"/>
      <stop offset="58%" stop-color="#fff8e2" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="streakV" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{GOLD}" stop-opacity="0"/>
      <stop offset="50%" stop-color="#fff8e2" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="streakE" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{EMER}" stop-opacity="0"/>
      <stop offset="44%" stop-color="{EMER_HI}" stop-opacity="0.45"/>
      <stop offset="50%" stop-color="#eafff6" stop-opacity="0.85"/>
      <stop offset="56%" stop-color="{EMER_HI}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="streakEV" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{EMER}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{EMER_HI}" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="auraG" cx="0.5" cy="0.55" r="0.5">
      <stop offset="0%" stop-color="{EMER}" stop-opacity="0.32"/>
      <stop offset="48%" stop-color="{EMER}" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="washHi" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="{EMER_HI}" stop-opacity="0.26"/>
      <stop offset="55%" stop-color="{EMER}" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="washLo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="{EMER}" stop-opacity="0.24"/>
      <stop offset="55%" stop-color="{EMER}" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="beamG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{EMER_HI}" stop-opacity="0.32"/>
      <stop offset="55%" stop-color="{EMER}" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="floorG" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="{EMER_HI}" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="scanG" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="{EMER_HI}" stop-opacity="0.55"/>
      <stop offset="42%" stop-color="{EMER}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sweepG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{EMER_HI}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{EMER_HI}" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="{EMER_HI}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="edgeG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{GOLD}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{GOLD}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="edgeE" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{EMER_HI}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{EMER_HI}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{EMER_HI}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="vigK" cx="0.5" cy="0.45" r="0.82">
      <stop offset="52%" stop-color="#000000" stop-opacity="0"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0.55"/>
    </radialGradient>
    <g id="gImg"><image href="{GAUNTLET}"
      x="{GBX}" y="{GBY}" width="{GBW}" height="{GBH}"
      preserveAspectRatio="xMidYMax meet"/></g>
    <g id="dImg"><image href="{DOOM}" x="{DX}" y="{DY}"
      width="{DSZ}" height="{DSZ}" preserveAspectRatio="xMidYMax meet"/></g>
  </defs>

  <rect width="{W}" height="{H}" fill="url(#bgK)"/>
  {head()}
  {stats_block()}
  {calendar()}
  {grid()}
  {sweeps()}
  {legends()}
  {gauntlet()}
  {doom()}
  <rect width="{W}" height="{H}" fill="url(#vigK)" pointer-events="none"/>
</svg>
'''

if __name__ == "__main__":
    out = os.path.join(ASSETS, "body-04.svg")
    open(out, "w").write(DOC)
    import xml.etree.ElementTree as ET
    ET.parse(out)
    print(f"wrote {len(DOC) / 1024:.1f} KB -> {out}  VALID")
