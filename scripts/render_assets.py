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
    # A (left leg, right leg, crossbar)
    [(426,132),(442,60),(458,60),(441,132)],
    [(442,60),(458,60),(474,132),(463,132)],
    [(438,103),(462,103),(464,113),(436,113)],
    # V
    [(486,60),(497,60),(510,118),(523,60),(534,60),(517,132),(503,132)],
    # E
    [(546,60),(590,60),(590,70),(556,70),(556,91),(584,91),(584,101),(556,101),(556,122),(590,122),(590,132),(546,132)],
    # R (stem, top bar, right bowl, bottom bar, diagonal leg)
    [(602,60),(612,60),(612,132),(602,132)],
    [(612,60),(638,60),(648,70),(612,70)],
    [(638,60),(648,70),(648,91),(638,100),(638,70)],
    [(612,92),(646,92),(638,102),(612,102)],
    [(625,100),(637,100),(650,132),(638,132)],
]

def xform(pts, scale, dx=0, dy=0):
    return [((x + dx) * scale, (y + dy) * scale) for (x, y) in pts]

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

def render_wordmark_frame(width, height, dark=True, t=1.0):
    """t=0.0 is collapsed <🕷>, t=1.0 is expanded <NET🕷EAVER>."""
    ss = 2
    w, h = width * ss, height * ss
    bg = DARK_BG if dark else LIGHT_BG
    struct = DARK_STRUCT if dark else LIGHT_STRUCT
    blue = DARK_BLUE if dark else LIGHT_BLUE

    img = Image.new("RGB", (w, h), bg)
    draw = ImageDraw.Draw(img)

    scale = w / 720.0
    dy = (h / scale - 200.0) / 2.0

    # Spider anchored at x=181
    for pts, kind in SPIDER_POLYS:
        draw.polygon(xform(pts, scale, 181, dy), fill=blue if kind == "blue" else struct)

    # Letters reveal via opacity blend + slight slide
    alpha = max(0.0, min(1.0, (t - 0.2) / 0.8))
    if alpha > 0.02:
        l_col = tuple(int(bg[i] + (struct[i] - bg[i]) * alpha) for i in range(3))
        slide_l = (1.0 - t) * 48.0
        slide_r = -(1.0 - t) * 48.0
        for pts in LETTERS_LEFT:
            draw.polygon(xform(pts, scale, slide_l, dy), fill=l_col)
        for pts in LETTERS_RIGHT:
            draw.polygon(xform(pts, scale, slide_r, dy), fill=l_col)

    # Brackets slide smoothly
    bx_l = (1.0 - t) * 183.0
    bx_r = -(1.0 - t) * 301.0
    draw.polygon(xform(LEFT_BRACKET, scale, bx_l, dy), fill=struct)
    draw.polygon(xform(RIGHT_BRACKET, scale, bx_r, dy), fill=struct)

    return img.resize((width, height), Image.Resampling.LANCZOS)

def ease_in_out(x):
    return 0.5 * (1 - math.cos(math.pi * x))

def build_morph_gif(path, dark=True):
    frames = []
    durations = []
    # Hold collapsed
    f0 = render_wordmark_frame(720, 200, dark=dark, t=0.0)
    frames.append(f0); durations.append(900)
    # Expand
    for i in range(1, 15):
        t = ease_in_out(i / 14.0)
        frames.append(render_wordmark_frame(720, 200, dark=dark, t=t))
        durations.append(35)
    # Hold expanded
    f1 = render_wordmark_frame(720, 200, dark=dark, t=1.0)
    frames.append(f1); durations.append(1400)
    # Collapse
    for i in range(1, 15):
        t = 1.0 - ease_in_out(i / 14.0)
        frames.append(render_wordmark_frame(720, 200, dark=dark, t=t))
        durations.append(35)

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
