from __future__ import annotations

import json
from pathlib import Path
from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "dist" / "black-kitty"
ART_CELL = 64
CELL_W = 192
CELL_H = 208
COLS = 8
ROWS = 11
PREVIEW_SCALE = 4

TRANSPARENT = (0, 0, 0, 0)
OUTLINE = "#161419"
FUR = "#27242b"
FUR_LIGHT = "#39343d"
EAR = "#725462"
EYE = "#fff5dc"
NOSE = "#e5b73b"
RED = "#d93648"
RED_DARK = "#a71f35"
CREAM = "#f4e9d1"
PINK = "#ef9eae"
PINK_LIGHT = "#f7bfd0"
PINK_DARK = "#b94c6b"
SILVER = "#b8b8c6"
SILVER_LIGHT = "#e6e3ea"
SCREEN = "#383947"
GOLD = "#ffc83d"


def poly(draw, points, fill, outline=OUTLINE, width=2):
    draw.polygon(points, fill=fill)
    draw.line(points + [points[0]], fill=outline, width=width, joint="curve")


def ellipse(draw, box, fill, outline=OUTLINE, width=2):
    draw.ellipse(box, fill=fill, outline=outline, width=width)


def line(draw, points, fill, width=2):
    draw.line(points, fill=fill, width=width)


def draw_pixel_sparkle(draw, x, y, size=5):
    line(draw, [(x - size, y), (x + size, y)], OUTLINE, 3)
    line(draw, [(x, y - size), (x, y + size)], OUTLINE, 3)
    line(draw, [(x - size + 1, y), (x + size - 1, y)], GOLD, 1)
    line(draw, [(x, y - size + 1), (x, y + size - 1)], GOLD, 1)
    draw.point((x, y), fill=CREAM)


def draw_sleeping_scene(frame: int) -> Image.Image:
    image = Image.new("RGBA", (ART_CELL, ART_CELL), TRANSPARENT)
    draw = ImageDraw.Draw(image)
    breathe = [0, 0, -1, -1, 0, 0, 0, 0][frame]
    ear_twitch = 1 if frame == 4 else 0

    # A soft circular pet nest seen from slightly above and in front.
    ellipse(draw, (3, 26, 61, 62), PINK_DARK)
    ellipse(draw, (5, 25, 59, 57), PINK)
    ellipse(draw, (10, 30, 54, 52), PINK_LIGHT)
    draw.rectangle((5, 44, 59, 55), fill=PINK)
    draw.rectangle((7, 51, 57, 59), fill=PINK_DARK)
    line(draw, [(8, 48), (15, 52), (23, 50), (31, 54),
                (40, 51), (49, 54), (57, 50)], PINK_LIGHT, 2)
    for x, y in ((11, 52), (18, 55), (29, 54), (39, 55), (49, 52)):
        draw.rectangle((x, y, x + 3, y + 3), fill=PINK)

    # Curled torso and tail sit inside the raised rim on the right.
    ellipse(draw, (30, 30 + breathe, 55, 49 + breathe), FUR)
    ellipse(draw, (40, 36 + breathe, 57, 52 + breathe), FUR)
    line(draw, [(48, 40 + breathe), (53, 44 + breathe),
                (49, 48 + breathe), (43, 47 + breathe)], FUR_LIGHT, 2)

    # Front-facing sleeping head fills the center of the nest.
    poly(draw, [(14, 34 + breathe), (17, 20 + breathe),
                (27, 31 + breathe)], FUR)
    poly(draw, [(35, 30 + breathe), (45, 20 + breathe + ear_twitch),
                (48, 35 + breathe)], FUR)
    poly(draw, [(18, 30 + breathe), (19, 25 + breathe),
                (24, 31 + breathe)], EAR, width=1)
    poly(draw, [(39, 29 + breathe), (43, 25 + breathe),
                (44, 33 + breathe)], EAR, width=1)
    draw.rounded_rectangle((11, 28 + breathe, 48, 48 + breathe), radius=10,
                           fill=FUR, outline=OUTLINE, width=2)
    draw.rectangle((15, 32 + breathe, 45, 41 + breathe), fill=FUR)
    line(draw, [(18, 39 + breathe), (24, 40 + breathe)], OUTLINE, 2)
    line(draw, [(35, 40 + breathe), (41, 39 + breathe)], OUTLINE, 2)
    ellipse(draw, (27, 41 + breathe, 32, 45 + breathe), NOSE, width=1)
    for dy, slope in ((36, -1), (40, 0), (44, 1)):
        line(draw, [(13, dy + breathe), (6, dy + breathe + slope)], OUTLINE, 1)
        line(draw, [(46, dy + breathe), (53, dy + breathe + slope)], OUTLINE, 1)

    # Bow remains attached to her left ear.
    ellipse(draw, (35, 20 + breathe, 44, 30 + breathe), RED)
    ellipse(draw, (42, 22 + breathe, 51, 32 + breathe), RED)
    ellipse(draw, (40, 24 + breathe, 46, 30 + breathe), RED_DARK, width=1)

    # Two forepaws rest side by side beneath the chin.
    ellipse(draw, (17, 43 + breathe, 29, 52 + breathe), FUR)
    ellipse(draw, (29, 43 + breathe, 41, 52 + breathe), FUR)
    line(draw, [(20, 49 + breathe), (25, 49 + breathe)], FUR_LIGHT, 1)
    line(draw, [(32, 49 + breathe), (37, 49 + breathe)], FUR_LIGHT, 1)

    if frame in (1, 2):
        draw.text((8, 18 - (frame - 1) * 2), "z", fill=PINK_DARK)
    if frame == 2:
        draw.text((5, 11), "Z", fill=GOLD)
    return image


def draw_laptop(draw, frame: int):
    screen_glow = SILVER_LIGHT if frame in (1, 4) else SILVER
    # Only the back shell faces the viewer; the screen and keyboard face Kitty.
    poly(draw, [(5, 32), (38, 36), (43, 57), (2, 53)], screen_glow)
    poly(draw, [(8, 35), (35, 38), (39, 53), (6, 50)], SILVER, width=1)
    line(draw, [(8, 35), (35, 38)], SILVER_LIGHT, 1)
    poly(draw, [(2, 53), (43, 57), (48, 60), (5, 56)], SILVER_LIGHT)


def draw_typing_paws(draw, frame: int):
    tap = [-1, 1, 0, 1, -1, 0, 0, 0][frame]
    # Paws peek over the hidden keyboard edge, carrying the typing motion.
    ellipse(draw, (29 + tap, 44, 38 + tap, 52), FUR)
    ellipse(draw, (39 - tap, 47, 48 - tap, 55), FUR)


def draw_working_scene(frame: int) -> Image.Image:
    image = Image.new("RGBA", (ART_CELL, ART_CELL), TRANSPARENT)
    draw = ImageDraw.Draw(image)
    bob = [0, -1, 0, -1, 0, -1, 0, 0][frame]

    # Kitty sits behind and to the right of the laptop, turned toward its screen.
    ellipse(draw, (40, 52 + bob, 53, 61 + bob), FUR)
    poly(draw, [(34, 38 + bob), (52, 41 + bob), (55, 58 + bob),
                (38, 55 + bob)], RED)
    poly(draw, [(35, 44 + bob), (53, 46 + bob), (54, 49 + bob),
                (36, 47 + bob)], CREAM, width=1)
    poly(draw, [(36, 51 + bob), (54, 53 + bob), (54, 56 + bob),
                (37, 54 + bob)], CREAM, width=1)

    poly(draw, [(27, 25 + bob), (29, 10 + bob), (39, 22 + bob)], FUR)
    poly(draw, [(46, 21 + bob), (56, 12 + bob), (58, 28 + bob)], FUR)
    poly(draw, [(30, 22 + bob), (31, 16 + bob), (36, 22 + bob)], EAR, width=1)
    poly(draw, [(50, 21 + bob), (55, 17 + bob), (56, 24 + bob)], EAR, width=1)
    draw.rounded_rectangle((24, 20 + bob, 60, 43 + bob), radius=11,
                           fill=FUR, outline=OUTLINE, width=2)
    draw.rectangle((28, 24 + bob, 57, 36 + bob), fill=FUR)
    line(draw, [(28, 24 + bob), (54, 24 + bob)], FUR_LIGHT, 1)

    # Eyes and nose shift left toward the laptop.
    ellipse(draw, (31, 29 + bob, 35, 36 + bob), EYE, width=1)
    ellipse(draw, (44, 28 + bob, 48, 35 + bob), EYE, width=1)
    ellipse(draw, (35, 36 + bob, 40, 40 + bob), NOSE, width=1)
    for dy, slope in ((29, -1), (34, 0), (38, 1)):
        line(draw, [(26, dy + bob), (18, dy + bob + slope)], EYE, 1)
        line(draw, [(57, dy + bob), (62, dy + bob + slope)], EYE, 1)

    ellipse(draw, (48, 13 + bob, 57, 23 + bob), RED)
    ellipse(draw, (54, 15 + bob, 62, 25 + bob), RED)
    ellipse(draw, (53, 17 + bob, 59, 23 + bob), RED_DARK, width=1)

    draw_laptop(draw, frame)
    draw_typing_paws(draw, frame)
    draw.point((31, 26 + bob), fill="#4a414b")
    return image


def draw_cat(state: str, frame: int) -> Image.Image:
    if state == "idle":
        return draw_sleeping_scene(frame)
    if state == "running":
        return draw_working_scene(frame)
    if state == "review":
        return draw_cat("jumping", min(frame, 4))

    image = Image.new("RGBA", (ART_CELL, ART_CELL), TRANSPARENT)
    draw = ImageDraw.Draw(image)

    bob = 0
    lean = 0
    look = 0
    blink = False
    arm_l = (20, 47)
    arm_r = (44, 47)
    foot_l = (23, 57)
    foot_r = (39, 57)
    ears_down = 0

    if state in ("right", "left"):
        direction = 1 if state == "right" else -1
        lean = direction
        look = direction * 2
        bob = [0, -1, -2, -1, 0, -1, -2, -1][frame]
        stride = [-3, -1, 2, 3, 2, 0, -2, -3][frame]
        foot_l = (23 + direction * stride, 57 + abs(stride) // 2)
        foot_r = (39 - direction * stride, 57 + abs(stride) // 2)
        arm_l = (20 - direction * stride // 2, 46)
        arm_r = (44 + direction * stride // 2, 46)
    elif state == "waving":
        wave = [0, 4, 7, 4, 0, 0, 0, 0][frame]
        arm_r = (47 + wave // 3, 44 - wave)
        bob = -1 if frame in (1, 2, 3) else 0
    elif state == "jumping":
        bob = [2, -3, -9, -4, 0, 0, 0, 0][frame]
        foot_l = (24, 57 - min(2, -bob // 3))
        foot_r = (38, 57 - min(2, -bob // 3))
        arm_l = (17, 45 + bob // 3)
        arm_r = (47, 45 + bob // 3)
    elif state == "failed":
        bob = [0, 1, 1, 2, 2, 1, 2, 2][frame]
        ears_down = [0, 1, 2, 3, 3, 2, 3, 3][frame]
        blink = frame >= 2
        arm_l = (21, 50)
        arm_r = (43, 50)
    elif state == "waiting":
        bob = [0, -1, 0, -1, 0, 0, 0, 0][frame]
        look = [-2, -1, 0, 1, 2, 0, 0, 0][frame]
        arm_l = (22, 47)
        arm_r = (42, 47)
    elif state == "running":
        bob = [0, -1, 0, -1, 0, -1, 0, 0][frame]
        arm_l = (20, 48)
        arm_r = (44, 48)
        look = [0, 1, 1, 0, -1, 0, 0, 0][frame]
    elif state == "review":
        bob = [0, -1, -2, -1, 0, -1, 0, 0][frame]
        arm_l = (18, 45 if frame in (1, 2, 3) else 47)
        arm_r = (46, 45 if frame in (1, 2, 3) else 47)
        blink = frame == 4
    elif state == "look-up":
        bob = -1
        look = [-2, -1, 0, 1, 2, 1, 0, -1][frame]
    elif state == "look-down":
        bob = 1
        look = [-2, -1, 0, 1, 2, 1, 0, -1][frame]
        arm_l = (22, 49)
        arm_r = (42, 49)

    ox = lean
    oy = bob

    # Back ear silhouettes.
    poly(draw, [(13 + ox, 24 + oy + ears_down), (15 + ox, 8 + oy + ears_down),
                (27 + ox, 20 + oy)], FUR)
    poly(draw, [(37 + ox, 20 + oy), (49 + ox, 8 + oy + ears_down),
                (51 + ox, 25 + oy + ears_down)], FUR)
    poly(draw, [(17 + ox, 20 + oy), (18 + ox, 13 + oy + ears_down),
                (23 + ox, 19 + oy)], EAR, width=1)
    poly(draw, [(41 + ox, 19 + oy), (46 + ox, 13 + oy + ears_down),
                (47 + ox, 21 + oy)], EAR, width=1)

    # Feet and body are behind the head.
    ellipse(draw, (foot_l[0] - 7 + ox, foot_l[1] - 4 + oy,
                   foot_l[0] + 6 + ox, foot_l[1] + 4 + oy), FUR)
    ellipse(draw, (foot_r[0] - 6 + ox, foot_r[1] - 4 + oy,
                   foot_r[0] + 7 + ox, foot_r[1] + 4 + oy), FUR)
    draw.rounded_rectangle((20 + ox, 39 + oy, 44 + ox, 57 + oy), radius=7,
                           fill=RED, outline=OUTLINE, width=2)
    draw.rectangle((21 + ox, 43 + oy, 43 + ox, 46 + oy), fill=CREAM)
    draw.rectangle((21 + ox, 49 + oy, 43 + ox, 52 + oy), fill=CREAM)
    line(draw, [(21 + ox, 43 + oy), (43 + ox, 43 + oy)], RED_DARK, 1)
    line(draw, [(21 + ox, 52 + oy), (43 + ox, 52 + oy)], RED_DARK, 1)

    ellipse(draw, (arm_l[0] - 5 + ox, arm_l[1] - 5 + oy,
                   arm_l[0] + 4 + ox, arm_l[1] + 5 + oy), FUR)
    ellipse(draw, (arm_r[0] - 4 + ox, arm_r[1] - 5 + oy,
                   arm_r[0] + 5 + ox, arm_r[1] + 5 + oy), FUR)

    # Head.
    draw.rounded_rectangle((10 + ox, 17 + oy, 54 + ox, 43 + oy), radius=12,
                           fill=FUR, outline=OUTLINE, width=2)
    draw.rectangle((14 + ox, 21 + oy, 50 + ox, 36 + oy), fill=FUR)
    line(draw, [(15 + ox, 21 + oy), (49 + ox, 21 + oy)], FUR_LIGHT, 1)

    # Whiskers are warm white for contrast on black fur.
    for dy, slope in ((27, -1), (32, 0), (36, 1)):
        line(draw, [(12 + ox, dy + oy), (3 + ox, dy + oy + slope)], EYE, 1)
        line(draw, [(52 + ox, dy + oy), (61 + ox, dy + oy + slope)], EYE, 1)

    eye_y = 27 + oy
    if blink:
        line(draw, [(21 + ox + look, eye_y + 3), (25 + ox + look, eye_y + 3)], EYE, 2)
        line(draw, [(39 + ox + look, eye_y + 3), (43 + ox + look, eye_y + 3)], EYE, 2)
    else:
        ellipse(draw, (21 + ox + look, eye_y, 25 + ox + look, eye_y + 7), EYE, width=1)
        ellipse(draw, (39 + ox + look, eye_y, 43 + ox + look, eye_y + 7), EYE, width=1)
    ellipse(draw, (30 + ox + look // 2, 33 + oy, 35 + ox + look // 2, 37 + oy), NOSE, width=1)

    # Red bow: two loops and center knot, with slight pixel asymmetry.
    ellipse(draw, (43 + ox, 12 + oy + ears_down, 54 + ox, 23 + oy + ears_down), RED)
    ellipse(draw, (51 + ox, 14 + oy + ears_down, 61 + ox, 25 + oy + ears_down), RED)
    ellipse(draw, (49 + ox, 16 + oy + ears_down, 55 + ox, 22 + oy + ears_down), RED_DARK, width=1)

    if state == "running":
        draw_laptop(draw, frame)
        draw_typing_paws(draw, frame)

    if state == "jumping" and frame == 2:
        draw_pixel_sparkle(draw, 10, 17, 5)
        draw_pixel_sparkle(draw, 55, 22, 4)
        draw_pixel_sparkle(draw, 7, 35, 2)
        draw_pixel_sparkle(draw, 58, 39, 2)

    # A few deliberate print flecks, stable enough to avoid animation noise.
    draw.point((18 + ox, 24 + oy), fill="#4a414b")
    draw.point((47 + ox, 39 + oy), fill="#151318")
    return image


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    states = ["idle", "right", "left", "waving", "jumping", "failed", "waiting", "running", "review", "look-up", "look-down"]
    used_frames = {
        "idle": 6,
        "right": 8,
        "left": 8,
        "waving": 4,
        "jumping": 5,
        "failed": 8,
        "waiting": 6,
        "running": 6,
        "review": 6,
        "look-up": 8,
        "look-down": 8,
    }
    sheet = Image.new("RGBA", (CELL_W * COLS, CELL_H * ROWS), TRANSPARENT)
    frames = []
    for row, state in enumerate(states):
        row_frames = []
        for col in range(COLS):
            frame = draw_cat(state, col)
            if col < used_frames[state]:
                scaled = frame.resize((CELL_W, ART_CELL * 3), Image.Resampling.NEAREST)
                sheet.alpha_composite(scaled, (col * CELL_W, row * CELL_H + CELL_H - scaled.height - 3))
            row_frames.append(frame.resize((ART_CELL * PREVIEW_SCALE, ART_CELL * PREVIEW_SCALE), Image.Resampling.NEAREST))
        frames.append(row_frames)

    sheet_path = OUT / "spritesheet.png"
    sheet.save(sheet_path, optimize=True)
    draw_cat("idle", 0).resize((256, 256), Image.Resampling.NEAREST).save(OUT / "preview.png")

    for row, state in enumerate(states):
        seq = frames[row][:used_frames[state]]
        seq[0].save(OUT / f"preview-{state}.gif", save_all=True, append_images=seq[1:],
                    duration=150, loop=0, disposal=2, transparency=0)

    contact = Image.new("RGBA", (CELL_W * COLS, CELL_H * ROWS), "#f2eee6")
    contact.alpha_composite(sheet)
    contact.save(OUT / "contact-sheet.png")

    action_preview = Image.new("RGBA", (ART_CELL * PREVIEW_SCALE * 3, ART_CELL * PREVIEW_SCALE), "#f2eee6")
    for index, (state, frame) in enumerate((("idle", 2), ("running", 3), ("jumping", 2))):
        still = draw_cat(state, frame).resize(
            (ART_CELL * PREVIEW_SCALE, ART_CELL * PREVIEW_SCALE),
            Image.Resampling.NEAREST,
        )
        action_preview.alpha_composite(still, (index * ART_CELL * PREVIEW_SCALE, 0))
    action_preview.save(OUT / "action-preview.png")

    manifest = {
        "displayName": "Black Kitty",
        "description": "A retro black pixel kitty in a red striped dress.",
        "spriteVersionNumber": 2,
        "spritesheetPath": "spritesheet.png",
    }
    (OUT / "pet.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(OUT), "sheet": str(sheet_path), "size": sheet.size}))


if __name__ == "__main__":
    main()
