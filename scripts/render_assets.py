#!/usr/bin/env python3
"""Render pixel-sharp PNGs and looping morph GIFs directly from exact NetWeaver vector coordinates."""
import os
import math
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PNG_DIR = os.path.join(ROOT, "assets", "png")
MOTION_DIR = os.path.join(ROOT, "assets", "motion")
os.makedirs(PNG_DIR, exist_ok=True)
os.makedirs(MOTION_DIR, exist_ok=True)

DARK_BG = (2, 6, 24)
LIGHT_BG = (255, 255, 255)
DARK_STRUCT = (255, 255, 255)
LIGHT_STRUCT = (7, 14, 33)
DARK_BLUE = (90, 148, 255)
LIGHT_BLUE = (26, 84, 240)

SPIDER_POLYS = [
    ([(74,36),(65,44),(65,78),(95,96),(65,114),(65,148),(74,156),(74,120),(105,96),(74,72)], "blue"),
    ([(166,36),(175,44),(175,78),(145,96),(175,114),(175,148),(166,156),(166,120),(135,96),(166,72)], "blue"),
    ([(82,38),(91,38),(91,68),(158,118),(158,154),(149,154),(149,124),(82,74)], "struct"),
    ([(158,38),(149,38),(149,68),(82,118),(82,154),(91,154),(91,124),(158,74)], "struct"),
    ([(82,38),(82,34),(103,13),(103,26),(91,38)], "blue"),
    ([(158,38),(158,34),(137,13),(137,26),(149,38)], "blue"),
    ([(82,154),(82,158),(103,179),(103,166),(91,154)], "blue"),
    ([(158,154),(158,158),(137,179),(137,166),(149,154)], "blue"),
    ([(116,92),(104,76),(104,52),(111,42),(111,73),(120,86),(120,92)], "struct"),
    ([(124,92),(136,76),(136,52),(129,42),(129,73),(120,86),(120,92)], "struct"),
    ([(111,51),(120,48),(129,51),(129,57),(120,54),(111,57)], "blue"),
    ([(120,111),(129,120),(129,146),(120,155),(111,146),(111,120)], "blue"),
    ([(114,98),(100,115),(100,151),(114,165),(117,158),(107,148),(107,118),(120,105),(133,118),(133,148),(123,158),(126,165),(140,151),(140,115),(126,98)], "struct"),
]

LEFT_BRACKET = [(54,60),(18,96),(54,132),(54,117),(33,96),(54,75)]
RIGHT_BRACKET = [(666,60),(702,96),(666,132),(666,117),(687,96),(666,75)]

# Letters as clean polygon lists (A and R split cleanly for PIL polygon rendering)
LETTERS_LEFT = [
    [(70,132),(70,60),(81,60),(106,112),(106,60),(116,60),(116,132),(105,132),(80,80),(80,132)], # N
    [(128,60),(172,60),(172,70),(138,70),(138,91),(166,91),(166,101),(138,101),(138,122),(172,122),(172,132),(128,132)], # E
    [(184,60),(232,60),(232,70),(213,70),(213,132),(203,132),(203,70),(184,70)], # T
]

LETTERS_RIGHT = [
    [(370,60),(414,60),(414,70),(380,70),(380,91),(408,91),(408,101),(380,101),(380,122),(414,122),(414,132),(370,132)], # E
    # A (exact symmetric 11px legs + crossbar matching SVG)
    [(426,132),(442,60),(450,60),(450,72),(437,132)],
    [(450,60),(458,60),(474,132),(463,132),(450,72)],
    [(441,103),(459,103),(461,113),(439,113)],
    # V
    [(486,60),(497,60),(510,118),(523,60),(534,60),(517,132),(503,132)],
    # E
    [(546,60),(590,60),(590,70),(556,70),(556,91),(584,91),(584,101),(556,101),(556,122),(590,122),(590,132),(546,132)],
    # R (clean stem, top bar, right bowl, mid bar, leg)
    [(602,60),(612,60),(612,132),(602,132)],
    [(612,60),(638,60),(648,70),(612,70)],
    [(638,68),(648,70),(648,91),(638,94)],
    [(612,92),(646,92),(638,102),(612,102)],
    [(626,100),(638,100),(650,132),(638,132)],
]

def xform(pts, scale, dx=0, dy=0, pulse=1.0, cx=301.0, cy=96.0):
    out = []
    for (x, y) in pts:
        px = (x + dx - cx) * pulse + cx if pulse != 1.0 else (x + dx)
        py = (y + dy - cy) * pulse + cy if pulse != 1.0 else (y + dy)
        out.append((px * scale, py * scale))
    return out

def render_mark_png(size, path, dark=True, rounded_bg=False):
    ss = 4
    w = h = size * ss
    bg = DARK_BG if dark else LIGHT_BG
    struct = DARK_STRUCT if dark else LIGHT_STRUCT
    blue = DARK_BLUE if dark else LIGHT_BLUE
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0) if rounded_bg else bg + (255,))
    draw = ImageDraw.Draw(img)
    if rounded_bg:
        r = int(w * 0.22)
        draw.rounded_rectangle([0, 0, w-1, h-1], radius=r, fill=bg + (255,))
        draw.rounded_rectangle([2*ss, 2*ss, w-1-2*ss, h-1-2*ss], radius=max(1, r-2*ss), outline=blue + (150,), width=max(1, int(size*0.025)*ss))

    pad = w * 0.14
    scale = (w - 2 * pad) / 240.0
    dx = pad / scale
    dy = (h - 200 * scale) / (2 * scale)

    # Brackets
    draw.polygon(xform([(56,60),(20,96),(56,132),(56,117),(35,96),(56,75)], scale, dx, dy), fill=struct)
    draw.polygon(xform([(184,60),(220,96),(184,132),(184,117),(205,96),(184,75)], scale, dx, dy), fill=struct)
    for pts, kind in SPIDER_POLYS:
        draw.polygon(xform(pts, scale, dx, dy), fill=blue if kind == "blue" else struct)

    out = img.resize((size, size), Image.Resampling.LANCZOS)
    out.save(path, "PNG")

def render_wordmark_frame(width, height, dark=True, t=1.0, pulse=1.0):
    """t=0.0 is collapsed <🕷>, t=1.0 is expanded <NET🕷EAVER>. Letters are strictly shutter-masked between < and >."""
    ss = 2
    w, h = width * ss, height * ss
    bg = DARK_BG if dark else LIGHT_BG
    struct = DARK_STRUCT if dark else LIGHT_STRUCT
    blue = DARK_BLUE if dark else LIGHT_BLUE

    img = Image.new("RGB", (w, h), bg)
    scale = w / 720.0
    dy = (h / scale - 200.0) / 2.0

    bx_l = (1.0 - t) * 183.0
    bx_r = -(1.0 - t) * 301.0

    # Chevron < ... > polygon mask hidden directly underneath the < and > bracket strokes
    bx_l_clamped = bx_l
    bx_r_clamped = bx_r
    if t > 0.03:
        letter_layer = Image.new("RGB", (w, h), bg)
        ldraw = ImageDraw.Draw(letter_layer)
        slide_l = max(0.0, 1.0 - t) * 28.0
        slide_r = -max(0.0, 1.0 - t) * 28.0
        for pts in LETTERS_LEFT:
            ldraw.polygon(xform(pts, scale, slide_l, dy), fill=struct)
        for pts in LETTERS_RIGHT:
            ldraw.polygon(xform(pts, scale, slide_r, dy), fill=struct)

        mask = Image.new("L", (w, h), 0)
        mdraw = ImageDraw.Draw(mask)
        chevron_poly = [
            (54.0 + bx_l_clamped, 56.0),
            (26.0 + bx_l_clamped, 96.0),
            (54.0 + bx_l_clamped, 136.0),
            (666.0 + bx_r_clamped, 136.0),
            (694.0 + bx_r_clamped, 96.0),
            (666.0 + bx_r_clamped, 56.0),
        ]
        mdraw.polygon(xform(chevron_poly, scale, 0.0, dy), fill=255)
        img.paste(letter_layer, (0, 0), mask)

    draw = ImageDraw.Draw(img)
    # Spider anchored at (301, 96) with optional micro-pulse
    for pts, kind in SPIDER_POLYS:
        draw.polygon(xform(pts, scale, 181, dy, pulse=pulse, cx=301.0, cy=96.0 + dy), fill=blue if kind == "blue" else struct)

    # Brackets on top
    draw.polygon(xform(LEFT_BRACKET, scale, bx_l, dy), fill=struct)
    draw.polygon(xform(RIGHT_BRACKET, scale, bx_r, dy), fill=struct)

    return img.resize((width, height), Image.Resampling.LANCZOS)

def spring_out(x):
    """Natural snappy spring with subtle ~2.5% overshoot and smooth settle."""
    if x <= 0.0: return 0.0
    if x >= 1.0: return 1.0
    return 1.0 - math.exp(-6.5 * x) * math.cos(3.8 * math.pi * x * 0.52)

def ease_in_back(x):
    """Crisp anticipation + fast snap-in collapse."""
    c1 = 1.2
    c3 = c1 + 1.0
    return 1.0 - (1.0 + c3 * ((x - 1.0) ** 3) + c1 * ((x - 1.0) ** 2)) if x > 0 else 1.0

def build_morph_gif(path, dark=True):
    frames = []
    durations = []
    # Hold collapsed
    frames.append(render_wordmark_frame(720, 200, dark=dark, t=0.0, pulse=1.0))
    durations.append(850)
    # Expand with spring + spider micro-pulse
    n_exp = 22
    for i in range(1, n_exp + 1):
        u = i / float(n_exp)
        t = spring_out(u)
        pulse = 1.0 + 0.045 * (math.sin(math.pi * u) ** 2)
        frames.append(render_wordmark_frame(720, 200, dark=dark, t=t, pulse=pulse))
        durations.append(24)
    # Hold expanded
    frames.append(render_wordmark_frame(720, 200, dark=dark, t=1.0, pulse=1.0))
    durations.append(1450)
    # Collapse with crisp snap-in
    n_col = 20
    for i in range(1, n_col + 1):
        u = i / float(n_col)
        t = max(0.0, min(1.02, 1.0 - (u ** 2.1)))
        pulse = 1.0 - 0.03 * math.sin(math.pi * u)
        frames.append(render_wordmark_frame(720, 200, dark=dark, t=t, pulse=pulse))
        durations.append(24)

    frames[0].save(path, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)

if __name__ == "__main__":
    render_mark_png(1080, os.path.join(PNG_DIR, "avatar-1080.png"), dark=True, rounded_bg=False)
    render_mark_png(512, os.path.join(PNG_DIR, "favicon-512.png"), dark=True, rounded_bg=True)
    render_mark_png(192, os.path.join(PNG_DIR, "favicon-192.png"), dark=True, rounded_bg=True)
    render_mark_png(180, os.path.join(PNG_DIR, "apple-touch-icon-180.png"), dark=True, rounded_bg=True)
    render_wordmark_frame(1440, 400, dark=True, t=1.0).save(os.path.join(PNG_DIR, "wordmark-dark-1440.png"), "PNG")
    render_wordmark_frame(1440, 400, dark=False, t=1.0).save(os.path.join(PNG_DIR, "wordmark-light-1440.png"), "PNG")
    build_morph_gif(os.path.join(MOTION_DIR, "netweaver-morph-dark.gif"), dark=True)
    build_morph_gif(os.path.join(MOTION_DIR, "netweaver-morph-light.gif"), dark=False)
    print("Rendered all PNGs and Morph GIFs successfully.")
