"""A cat secretly running a Christmas bakery: pure-stdlib PNG to /output/entry.png.

Scene: warm bakery at night, a cat in a tiny chef hat standing on a stool
behind a flour-dusted counter, oven glowing, gingerbread and cakes on
shelves, a small Christmas tree, 'CLOSED' sign turned to the window.
"""
import os
import struct
import zlib

W, H = 1024, 1024
px = bytearray(W * H * 3)


def set_px(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            set_px(x, y, rgb)


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                set_px(x, y, rgb)


def circle(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)


def tri(x0, y0, x1, y1, x2, y2, rgb):
    minx, maxx = min(x0, x1, x2), max(x0, x1, x2)
    miny, maxy = min(y0, y1, y2), max(y0, y1, y2)
    d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
    if d == 0:
        return
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            a = ((y1 - y2) * (x - x2) + (x2 - x1) * (y - y2)) / d
            b = ((y2 - y0) * (x - x2) + (x0 - x2) * (y - y2)) / d
            if a >= 0 and b >= 0 and a + b <= 1:
                set_px(x, y, rgb)


# Wall and floor
rect(0, 0, W, 760, (88, 52, 44))
rect(0, 760, W, H, (120, 78, 50))
for i in range(0, W, 128):
    rect(i, 760, i + 4, H, (96, 60, 38))
# Window with night sky, snow and a crescent moon (the secret: it is night)
rect(70, 80, 360, 420, (30, 38, 74))
rect(70, 80, 360, 96, (70, 44, 30)); rect(70, 404, 360, 420, (70, 44, 30))
rect(70, 80, 86, 420, (70, 44, 30)); rect(344, 80, 360, 420, (70, 44, 30))
rect(207, 80, 223, 420, (70, 44, 30)); rect(70, 242, 360, 258, (70, 44, 30))
circle(300, 150, 34, (246, 232, 180)); circle(318, 140, 30, (30, 38, 74))
for sx, sy in [(120, 140), (170, 200), (260, 300), (130, 330), (310, 350), (200, 120)]:
    circle(sx, sy, 5, (240, 244, 255))
rect(86, 380, 344, 404, (238, 242, 248))  # snow on sill
# CLOSED sign hanging in the window
rect(150, 270, 290, 330, (246, 238, 220))
rect(150, 270, 290, 278, (150, 40, 40))
for i, wd in enumerate([16, 14, 14, 14, 14, 16]):  # block letters hint
    rect(162 + i * 21, 292, 162 + i * 21 + wd, 316, (120, 34, 34))
# Shelves with cakes and jars (right wall)
for sy in (150, 300, 450):
    rect(640, sy + 70, 980, sy + 86, (70, 44, 30))
for cx, col in [(700, (226, 120, 130)), (800, (240, 200, 120)), (905, (150, 200, 150))]:
    rect(cx - 42, 180, cx + 42, 220, col)
    ellipse(cx, 180, 42, 14, (250, 244, 232))
    circle(cx, 164, 11, (200, 40, 50))
for cx in (690, 770, 850, 930):
    rect(cx - 24, 322, cx + 24, 370, (214, 170, 110))
    ellipse(cx, 322, 24, 9, (160, 60, 50))
# Oven with glowing door (left)
rect(90, 520, 360, 760, (60, 58, 66))
rect(120, 570, 330, 720, (40, 36, 40))
rect(132, 582, 318, 708, (244, 140, 50))
ellipse(225, 680, 70, 26, (252, 190, 80))
for bx in (150, 225, 300):
    circle(bx, 545, 13, (30, 30, 34))
# Gingerbread men cooling on a tray by the oven
for gx in (150, 225, 300):
    circle(gx, 648, 16, (168, 104, 52))
    rect(gx - 13, 662, gx + 13, 700, (168, 104, 52))
    circle(gx - 6, 644, 3, (250, 250, 250)); circle(gx + 6, 644, 3, (250, 250, 250))
# Christmas tree (right)
tri(880, 470, 790, 700, 970, 700, (34, 110, 60))
tri(880, 560, 770, 770, 990, 770, (28, 96, 52))
rect(862, 770, 898, 820, (90, 58, 34))
for ox, oy, col in [(850, 600, (220, 50, 60)), (910, 650, (246, 200, 70)),
                    (860, 710, (90, 150, 230)), (930, 730, (220, 50, 60)),
                    (880, 540, (246, 200, 70))]:
    circle(ox, oy, 13, col)
circle(880, 458, 16, (252, 214, 90))
# Counter across the middle, flour-dusted
rect(360, 640, 800, 680, (150, 98, 62))
rect(380, 680, 780, 900, (110, 70, 44))
for fx, fy, fr in [(450, 652, 46), (600, 648, 60), (720, 654, 40)]:
    ellipse(fx, fy, fr, 12, (246, 242, 234))
# Rolling pin, dough, mixing bowl on the counter
rect(420, 616, 560, 634, (214, 170, 110))
rect(402, 620, 420, 630, (150, 98, 62)); rect(560, 620, 578, 630, (150, 98, 62))
ellipse(660, 632, 56, 16, (240, 214, 170))
ellipse(745, 624, 42, 20, (190, 60, 60))
ellipse(745, 616, 38, 12, (250, 244, 232))
# Stool the cat stands on
rect(520, 880, 660, 900, (90, 58, 34))
rect(535, 900, 555, 990, (90, 58, 34)); rect(625, 900, 645, 990, (90, 58, 34))
# The cat: body behind counter, head, ears, chef hat, paws on the dough
ellipse(590, 700, 95, 130, (232, 150, 84))          # body
ellipse(590, 720, 58, 92, (250, 228, 200))          # belly
circle(590, 520, 92, (238, 160, 92))                # head
tri(512, 478, 528, 392, 578, 452, (238, 160, 92))   # left ear
tri(668, 478, 652, 392, 602, 452, (238, 160, 92))   # right ear
tri(528, 462, 536, 416, 562, 450, (246, 180, 170))
tri(652, 462, 644, 416, 618, 450, (246, 180, 170))
for sx in (545, 590, 635):                          # forehead stripes
    rect(sx - 6, 446, sx + 6, 478, (196, 112, 54))
# Chef hat
rect(520, 392, 660, 448, (250, 250, 246))
circle(545, 392, 42, (250, 250, 246)); circle(590, 372, 50, (250, 250, 246))
circle(638, 392, 42, (250, 250, 246))
rect(520, 434, 660, 448, (224, 220, 210))
# Face: wide caught-in-the-act eyes, nose, whiskers
circle(552, 522, 17, (250, 250, 250)); circle(628, 522, 17, (250, 250, 250))
circle(552, 524, 9, (30, 60, 40)); circle(628, 524, 9, (30, 60, 40))
circle(555, 520, 3, (255, 255, 255)); circle(631, 520, 3, (255, 255, 255))
tri(578, 552, 602, 552, 590, 568, (214, 110, 120))
ellipse(590, 582, 14, 8, (170, 80, 70))
for wy, dy in [(548, -8), (560, 0), (572, 8)]:
    for x in range(452, 540):
        set_px(x, wy + (x - 452) * dy // 88, (250, 246, 238))
    for x in range(640, 728):
        set_px(x, wy + (728 - x) * dy // 88, (250, 246, 238))
# Arms reaching to the dough, floury paws
ellipse(505, 640, 58, 26, (232, 150, 84))
ellipse(678, 640, 58, 26, (232, 150, 84))
circle(462, 646, 24, (250, 228, 200)); circle(720, 646, 24, (250, 228, 200))
# Tail curling out with a bauble caught on it
for t in range(90):
    ang = t / 90 * 3.6
    import math
    tx = int(680 + 90 * math.sin(ang)); ty = int(800 - 60 * t / 90 + 26 * math.cos(ang))
    circle(tx, ty, 17, (232, 150, 84))
circle(742, 742, 15, (220, 50, 60))
# Flour dusting on the cat's nose — caught red-pawed
circle(590, 548, 10, (250, 248, 242))
circle(566, 560, 7, (250, 248, 242)); circle(614, 560, 7, (250, 248, 242))
# Flour paw prints sneaking across the floor
for px_, py_ in [(180, 960), (260, 925), (345, 955), (425, 920)]:
    ellipse(px_, py_, 20, 15, (246, 242, 234))
    for dx in (-18, -6, 6, 18):
        circle(px_ + dx, py_ - 20, 7, (246, 242, 234))
# String lights across the top
import math
for x in range(0, W, 6):
    y = int(46 + 26 * math.sin(x / 130))
    set_px(x, y, (60, 40, 30))
for i, x in enumerate(range(40, W, 84)):
    y = int(46 + 26 * math.sin(x / 130))
    circle(x, y + 14, 11, [(220, 60, 60), (246, 200, 70), (80, 190, 110),
                           (90, 150, 230)][i % 4])

raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))


def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 9))
       + chunk(b"IEND", b""))
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as fh:
    fh.write(png)
print("wrote /output/entry.png", len(png), "bytes")
