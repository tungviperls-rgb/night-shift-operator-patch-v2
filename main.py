#!/usr/bin/env python3
"""Night Shift Operator — retro-futuristic mission patch (v2).

A sleepy retro robot operator inside a stitched circular mission patch:
one eye open, one eye drooping, holding an oversized steaming coffee mug,
waving with the other hand. Crescent moon, ringed planet, dashed orbit,
satellite and a chest control panel fill the deep-navy field, and a bold
ribbon banner across the bottom reads NIGHT SHIFT with a 03:00 clock
plaque on the chest. Pure stdlib drawing via stdlib_draw; deterministic.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stdlib_draw as sd

W = H = 2048
CX, CY = 1024, 1000

INK = (10, 18, 38)
NAVY = (13, 34, 72)
TEAL = (34, 178, 168)
TEAL_D = (18, 110, 116)
CYAN = (150, 242, 232)
CREAM = (246, 227, 193)
PAPER = (255, 244, 216)
ORANGE = (233, 107, 51)
ORANGE_D = (186, 70, 33)
RED = (222, 64, 64)
MUSTARD = (243, 184, 64)
PINK = (244, 142, 122)
SCREEN = (9, 40, 56)

# Stroke glyphs on a 4x6 grid; each glyph is a list of polylines.
GLYPHS = {
    "N": [[(0, 6), (0, 0), (4, 6), (4, 0)]],
    "I": [[(0.6, 0), (3.4, 0)], [(2, 0), (2, 6)], [(0.6, 6), (3.4, 6)]],
    "G": [[(4, 1.6), (2.9, 0.2), (1.3, 0), (0.2, 1.1), (0, 3),
           (0.2, 4.9), (1.3, 6), (3, 6), (4, 5.1), (4, 3.6), (2.3, 3.6)]],
    "H": [[(0, 0), (0, 6)], [(4, 0), (4, 6)], [(0, 3), (4, 3)]],
    "T": [[(0, 0), (4, 0)], [(2, 0), (2, 6)]],
    "S": [[(4, 1.1), (3, 0.1), (1.1, 0), (0.1, 1), (0.2, 2.4),
           (1.2, 3.1), (3, 3.6), (3.9, 4.5), (3.8, 5.6), (2.8, 6),
           (1, 6), (0, 5.1)]],
    "F": [[(4, 0), (0, 0), (0, 6)], [(0, 3), (3, 3)]],
    "E": [[(4, 0), (0, 0), (0, 6), (4, 6)], [(0, 3), (3, 3)]],
    "0": [[(1.2, 0), (2.8, 0), (4, 1.2), (4, 4.8), (2.8, 6), (1.2, 6),
           (0, 4.8), (0, 1.2), (1.2, 0)]],
    "3": [[(0.2, 0.6), (2.6, 0), (3.9, 1.2), (3.4, 2.7), (1.6, 3)],
          [(1.6, 3), (3.4, 3.3), (3.9, 4.8), (2.6, 6), (0.2, 5.4)]],
    ":": [],
    " ": [],
}


def draw_text(cv, text, cx, cy, height, color, shadow=None):
    """Bold rounded stroke text, centred on (cx, cy)."""
    unit = height / 6.0
    advance = 5.15 * unit
    total = advance * (len(text) - 1) + 4 * unit
    x0 = cx - total / 2.0
    y0 = cy - height / 2.0
    width = max(6, int(unit * 0.92))
    passes = [(shadow, int(unit * 0.32), int(unit * 0.32))] if shadow else []
    passes.append((color, 0, 0))
    for col, ox, oy in passes:
        for i, ch in enumerate(text):
            gx = x0 + i * advance + ox
            if ch == ":":
                for dy in (1.6, 4.4):
                    cv.ellipse(int(gx + 2 * unit), int(y0 + dy * unit + oy),
                               int(unit * 0.52), int(unit * 0.52), col)
                continue
            for line in GLYPHS[ch]:
                for a, b in zip(line, line[1:]):
                    cv.thick_line(gx + a[0] * unit, y0 + a[1] * unit + oy,
                                  gx + b[0] * unit, y0 + b[1] * unit + oy,
                                  col, width)


def stitch_ring(cv, radius, color, n, dash, width, phase=0.0):
    """Embroidered stitch dashes around a circle."""
    for i in range(n):
        a = phase + 2.0 * math.pi * i / n
        tx, ty = -math.sin(a), math.cos(a)
        px, py = CX + radius * math.cos(a), CY + radius * math.sin(a)
        cv.thick_line(px - tx * dash / 2, py - ty * dash / 2,
                      px + tx * dash / 2, py + ty * dash / 2, color, width)


def star_field(cv, n, seed, r_max):
    rng = sd.LCG(seed)
    placed = 0
    while placed < n:
        x = rng.randint(CX - r_max, CX + r_max)
        y = rng.randint(CY - r_max, CY + r_max)
        if (x - CX) ** 2 + (y - CY) ** 2 > r_max ** 2:
            continue
        r = rng.choice([3, 3, 4, 4, 5, 7])
        col = rng.choice([PAPER, CREAM, CYAN, MUSTARD, (180, 205, 240)])
        cv.ellipse(x, y, r, r, col)
        if r >= 7:
            cv.thick_line(x - 20, y, x + 20, y, col, 5)
            cv.thick_line(x, y - 20, x, y + 20, col, 5)
        placed += 1


def crescent(cv, x, y, r, color, cut):
    cv.ellipse(x, y, r, r, color, outline=INK, ow=10)
    cv.ellipse(x + int(r * 0.48), y - int(r * 0.28),
               int(r * 0.82), int(r * 0.82), cut)
    for dx, dy, cr in ((-0.45, 0.35, 0.16), (-0.62, -0.25, 0.12),
                       (-0.2, 0.62, 0.1)):
        cv.ellipse(x + int(dx * r), y + int(dy * r),
                   int(cr * r), int(cr * r), sd.shade(color, 0.82))


def main():
    cv = sd.Canvas(W, H, INK)

    # --- backdrop outside the patch -------------------------------------
    sd.vgrad(cv, 0, 0, W, H, [(0.0, (7, 11, 27)), (0.55, (16, 24, 52)),
                              (1.0, (26, 34, 64))])
    rng = sd.LCG(4242)
    for _ in range(260):
        x, y = rng.randint(0, W - 1), rng.randint(0, H - 1)
        if (x - CX) ** 2 + (y - CY) ** 2 < 985 ** 2:
            continue
        cv.ellipse(x, y, rng.choice([2, 3, 3, 4]), rng.choice([2, 3, 4]),
                   rng.choice([(120, 145, 195), (170, 190, 225), CREAM]))
    sd.speckle(cv, 0, 0, W, H, 5000,
               [(20, 30, 62), (10, 16, 38), (34, 46, 84)], seed=11)

    # --- patch body: merrowed cream edge, orange ring, navy field -------
    cv.ellipse(CX + 26, CY + 40, 952, 952, (4, 7, 18))          # drop shadow
    cv.ellipse(CX, CY, 950, 950, CREAM, outline=INK, ow=16)
    cv.ellipse(CX, CY, 902, 902, ORANGE, outline=INK, ow=8)
    cv.grad_ellipse(CX, CY, 848, 848, (30, 74, 132), (7, 22, 54),
                    outline=CREAM, ow=10)
    # soft teal glow behind the operator
    sd.radial_glow(cv, CX, 900, 640, 640, (26, 92, 122),
                   lambda y: sd.vgrad_color(
                       [(0.0, (30, 74, 132)), (1.0, (7, 22, 54))],
                       y, CY - 848, CY + 848),
                   inner=0.25, outer=1.0)

    # --- sky detail inside the field ------------------------------------
    star_field(cv, 340, 777, 815)
    # constellation, upper centre-left
    pts = [(640, 330), (760, 268), (880, 322), (972, 252), (1070, 318)]
    for a, b in zip(pts, pts[1:]):
        cv.thick_line(a[0], a[1], b[0], b[1], (110, 165, 215), 5)
    for x, y in pts:
        sd.sparkle(cv, x, y, 13, PAPER)
    # retro halftone dots fading up from the bottom of the field
    for row in range(7):
        y = 1690 - row * 52
        for col in range(26):
            x = 330 + col * 56 + (28 if row % 2 else 0)
            if (x - CX) ** 2 + (y - CY) ** 2 > 800 ** 2:
                continue
            r = max(2, 11 - row * 2)
            cv.ellipse(x, y, r, r, (30, 96, 140))
    # dashed orbit ring sweeping behind the robot
    tilt = math.radians(-17)
    prev = None
    for i in range(121):
        a = 2.0 * math.pi * i / 120
        ex, ey = 790 * math.cos(a), 300 * math.sin(a)
        x = CX + ex * math.cos(tilt) - ey * math.sin(tilt)
        y = 940 + ex * math.sin(tilt) + ey * math.cos(tilt)
        if prev is not None and (i // 4) % 2 == 0:
            cv.thick_line(prev[0], prev[1], x, y, MUSTARD, 11)
        prev = (x, y)
    # ringed planet, upper left
    cv.rotated_ellipse(492, 486, 196, 52, -18, MUSTARD, outline=INK, ow=8)
    cv.grad_ellipse(492, 470, 108, 108, (255, 176, 92), ORANGE_D,
                    outline=INK, ow=10)
    cv.arc(492, 470, 108, 108, 18, 162, ORANGE_D, 26)           # band
    cv.arc(492, 470, 84, 84, 30, 150, (255, 205, 140), 16)
    for dx, dy, r in ((-38, -30, 17), (30, 22, 13), (-8, 52, 10)):
        cv.ellipse(492 + dx, 470 + dy, r, r, sd.shade(ORANGE, 0.78))
    cv.arc(492, 486, 196, 52, 0, 180, MUSTARD, 20)              # ring front
    # crescent moon, upper right
    crescent(cv, 1548, 438, 118, MUSTARD, (24, 62, 112))
    sd.sparkle(cv, 1410, 330, 20, PAPER)
    sd.sparkle(cv, 1686, 596, 15, CYAN)
    # little satellite, right side
    cv.thick_line(1568, 760, 1470, 706, INK, 30)
    cv.thick_line(1568, 760, 1470, 706, CREAM, 16)
    cv.polygon([(1428, 652), (1522, 706), (1492, 758), (1398, 704)], TEAL)
    cv.polygon([(1428, 652), (1522, 706), (1492, 758), (1398, 704)], TEAL)
    for i in range(3):
        cv.thick_line(1436 + i * 26, 664 + i * 15, 1412 + i * 26,
                      706 + i * 15, INK, 6)
    cv.ellipse(1586, 772, 44, 44, ORANGE, outline=INK, ow=9)
    cv.ellipse(1586, 772, 17, 17, PAPER)
    # tiny rocket with a dotted trail, left side
    trail = [(300, 1090), (352, 1010), (398, 946), (438, 884)]
    for x, y in trail:
        cv.ellipse(x, y, 9, 9, (170, 205, 240))
    cv.rotated_ellipse(472, 822, 34, 74, 38, PAPER, outline=INK, ow=8)
    cv.ellipse(486, 796, 17, 17, TEAL, outline=INK, ow=6)
    cv.polygon([(428, 862), (392, 922), (452, 898)], RED)
    cv.polygon([(500, 876), (536, 926), (472, 906)], RED)
    cv.polygon([(446, 888), (468, 946), (492, 890)], MUSTARD)

    # --- operator: torso, arms, head ------------------------------------
    # raised waving arm (right) behind the hand
    cv.thick_line(1346, 1370, 1612, 1176, INK, 168)
    cv.thick_line(1346, 1370, 1612, 1176, TEAL_D, 122)
    cv.thick_line(1346, 1370, 1612, 1176, TEAL, 66)
    # coffee arm (left)
    cv.thick_line(706, 1376, 486, 1496, INK, 168)
    cv.thick_line(706, 1376, 486, 1496, TEAL_D, 122)
    cv.thick_line(706, 1376, 486, 1496, TEAL, 66)
    # torso jacket
    cv.polygon([(688, 1264), (1360, 1264), (1476, 1648), (572, 1648)], INK)
    cv.polygon([(712, 1288), (1336, 1288), (1444, 1624), (604, 1624)], TEAL_D)
    cv.polygon([(712, 1288), (1024, 1288), (1024, 1624), (604, 1624)],
               sd.shade(TEAL_D, 1.18))
    cv.thick_line(1024, 1296, 1024, 1620, INK, 12)              # zipper
    for i in range(6):
        cv.ellipse(1024, 1330 + i * 52, 8, 8, MUSTARD)
    # shoulder pads
    cv.ellipse(700, 1330, 118, 92, ORANGE, outline=INK, ow=12)
    cv.ellipse(1348, 1330, 118, 92, ORANGE, outline=INK, ow=12)
    cv.arc(700, 1330, 82, 60, 200, 340, ORANGE_D, 14)
    cv.arc(1348, 1330, 82, 60, 200, 340, ORANGE_D, 14)
    # neck + collar
    cv.rect(952, 1176, 1096, 1306, (120, 134, 150))
    cv.rect(952, 1176, 1096, 1216, (84, 98, 116))
    cv.polygon([(884, 1268), (1164, 1268), (1104, 1352), (944, 1352)], MUSTARD)
    cv.polygon([(884, 1268), (1164, 1268), (1104, 1352), (944, 1352)], MUSTARD)

    # chest control panel
    cv.rounded_rect(806, 1362, 1242, 1578, 44, NAVY, outline=INK, ow=12)
    cv.rounded_rect(830, 1386, 1218, 1554, 34, (18, 48, 92))
    # gauge
    cv.ellipse(922, 1462, 74, 74, PAPER, outline=INK, ow=10)
    for i in range(9):
        a = math.radians(150 + i * 30)
        cv.thick_line(922 + 52 * math.cos(a), 1462 + 52 * math.sin(a),
                      922 + 64 * math.cos(a), 1462 + 64 * math.sin(a), INK, 7)
    cv.thick_line(922, 1462, 922 + 48 * math.cos(math.radians(215)),
                  1462 + 48 * math.sin(math.radians(215)), RED, 13)
    cv.ellipse(922, 1462, 13, 13, INK)
    # buttons + toggle lights
    for i, col in enumerate([RED, MUSTARD, TEAL, CYAN]):
        cv.ellipse(1052 + i * 52, 1418, 19, 19, col, outline=INK, ow=6)
        cv.ellipse(1046 + i * 52, 1411, 6, 6, PAPER)
    for i in range(4):
        cv.rounded_rect(1036 + i * 52, 1460, 1064 + i * 52, 1496, 8,
                        (90, 200, 190) if i % 2 else MUSTARD, outline=INK, ow=5)
    # heartbeat / signal trace
    trace = [(850, 1536), (900, 1536), (926, 1498), (952, 1560),
             (978, 1536), (1030, 1536), (1054, 1506), (1080, 1554),
             (1104, 1536), (1196, 1536)]
    for a, b in zip(trace, trace[1:]):
        cv.thick_line(a[0], a[1], b[0], b[1], CYAN, 9)
    # clock plaque with 03:00, straddling the panel's lower edge
    cv.rounded_rect(884, 1568, 1164, 1664, 30, INK, outline=MUSTARD, ow=9)
    draw_text(cv, "03:00", CX, 1617, 66, MUSTARD)

    # head shell
    cv.rounded_rect(634, 552, 1414, 1214, 196, CREAM, outline=INK, ow=22)
    cv.rounded_rect(634, 552, 1414, 700, 196, ORANGE)           # helmet stripe
    cv.rect(634, 660, 1414, 700, ORANGE)
    cv.thick_line(660, 700, 1388, 700, INK, 12)
    for i in range(7):                                          # stripe rivets
        cv.ellipse(748 + i * 92, 628, 11, 11, PAPER, outline=INK, ow=5)
    cv.arc(1024, 884, 352, 316, 196, 262, (255, 252, 240), 30)  # shell shine
    for x, y in [(700, 760), (1348, 760), (700, 1140), (1348, 1140)]:
        cv.ellipse(x, y, 13, 13, (176, 158, 126), outline=INK, ow=5)
    # ear caps
    for ex in (622, 1426):
        cv.ellipse(ex, 902, 104, 124, ORANGE, outline=INK, ow=16)
        cv.ellipse(ex, 902, 62, 80, TEAL_D, outline=INK, ow=9)
        cv.ellipse(ex, 902, 26, 34, MUSTARD, outline=INK, ow=7)
        for dy in (-72, 72):
            cv.ellipse(ex, 902 + dy, 10, 10, PAPER)
    # antenna with beacon + signal arcs
    cv.thick_line(CX, 566, CX, 392, INK, 40)
    cv.thick_line(CX, 566, CX, 392, (196, 208, 222), 20)
    for r in (104, 152):
        cv.arc(CX, 352, r, r, 218, 322, CYAN, 15)
    sd.radial_glow(cv, CX, 352, 120, 120, (255, 120, 105),
                   lambda y: (26, 66, 118), inner=0.3, outer=1.0)
    cv.ellipse(CX, 352, 56, 56, RED, outline=INK, ow=12)
    cv.ellipse(CX - 18, 332, 16, 16, PAPER)

    # face screen
    cv.rounded_rect(728, 724, 1320, 1128, 150, SCREEN, outline=INK, ow=16)
    sd.radial_glow(cv, 920, 880, 330, 280, (16, 84, 104),
                   lambda y: SCREEN, inner=0.2, outer=1.0)
    for i in range(9):                                          # scanlines
        y = 768 + i * 42
        inset = 90 if i in (0, 8) else 34
        cv.thick_line(728 + inset, y, 1320 - inset, y, (16, 66, 84), 7)
    # left eye: wide awake
    cv.ellipse(902, 892, 66, 84, CYAN, outline=INK, ow=9)
    cv.ellipse(902, 902, 34, 48, (16, 90, 110))
    cv.ellipse(880, 856, 17, 17, PAPER)
    cv.arc(902, 806, 78, 44, 205, 335, MUSTARD, 20)             # raised brow
    # right eye: drooping shut (the night-shift gag)
    cv.ellipse(1146, 900, 66, 76, CYAN, outline=INK, ow=9)
    cv.polygon([(1072, 806), (1220, 806), (1220, 902), (1146, 934),
                (1072, 902)], SCREEN)
    cv.thick_line(1078, 896, 1146, 928, MUSTARD, 22)            # heavy lid
    cv.thick_line(1146, 928, 1214, 896, MUSTARD, 22)
    for dx in (-44, 0, 44):                                     # lashes
        cv.thick_line(1146 + dx, 922 - abs(dx) // 3, 1146 + dx, 952,
                      MUSTARD, 13)
    cv.thick_line(1078, 812, 1214, 826, MUSTARD, 18)            # flat brow
    # yawning mouth + cheeks
    cv.ellipse(1024, 1032, 48, 60, (24, 16, 30), outline=ORANGE, ow=11)
    cv.ellipse(1024, 1064, 30, 20, PINK)
    cv.ellipse(812, 1010, 52, 30, (196, 96, 92))
    cv.ellipse(1236, 1010, 52, 30, (196, 96, 92))
    # sleepy "Z" drifting from the drooping side
    for zx, zy, s in [(1368, 700, 34), (1436, 616, 46), (1524, 512, 60)]:
        cv.thick_line(zx - s, zy - s, zx + s, zy - s, CYAN, 17)
        cv.thick_line(zx + s, zy - s, zx - s, zy + s, CYAN, 17)
        cv.thick_line(zx - s, zy + s, zx + s, zy + s, CYAN, 17)

    # --- oversized coffee mug (left hand) -------------------------------
    for sx, ph in [(392, 0), (492, 1)]:                         # steam curls
        sd.bezier(cv, (sx, 1276), (sx - 64, 1180), (sx + 70, 1108),
                  (sx - 18, 1010 - ph * 26), (205, 226, 244), 24)
        sd.bezier(cv, (sx, 1276), (sx - 64, 1180), (sx + 70, 1108),
                  (sx - 18, 1010 - ph * 26), PAPER, 11)
    cv.arc(316, 1488, 96, 118, 96, 264, INK, 52)                # handle
    cv.arc(316, 1488, 96, 118, 96, 264, CREAM, 30)
    cv.rounded_rect(322, 1318, 648, 1668, 56, PAPER, outline=INK, ow=18)
    cv.ellipse(485, 1330, 163, 44, (94, 52, 32), outline=INK, ow=10)
    cv.ellipse(452, 1324, 74, 17, (146, 92, 58))                # coffee shine
    cv.rect(322, 1568, 648, 1618, ORANGE)                       # mug stripe
    crescent(cv, 462, 1458, 66, MUSTARD, PAPER)                 # mug emblem
    sd.sparkle(cv, 566, 1408, 17, ORANGE)
    cv.ellipse(640, 1520, 66, 58, CREAM, outline=INK, ow=13)    # gripping hand
    for i in range(3):
        cv.arc(616 + i * 30, 1496, 17, 24, 300, 90, INK, 8)

    # --- waving hand (right) ---------------------------------------------
    for dx, dy in [(-58, -96), (0, -118), (58, -96)]:
        cv.thick_line(1664 + dx // 2, 1136, 1664 + dx, 1136 + dy, INK, 62)
        cv.thick_line(1664 + dx // 2, 1136, 1664 + dx, 1136 + dy, CREAM, 40)
    cv.ellipse(1664, 1152, 96, 88, CREAM, outline=INK, ow=15)
    cv.arc(1664, 1166, 52, 40, 20, 160, (196, 172, 138), 10)

    # --- fabric grain + stitch rings (before crisp banner text) ---------
    sd.speckle(cv, 210, 190, 1840, 1820, 9000,
               [(36, 78, 128), (16, 44, 88), (52, 96, 146), (238, 220, 186)],
               seed=99, rmin=1, rmax=3)
    stitch_ring(cv, 926, NAVY, 72, 44, 13)
    stitch_ring(cv, 876, CREAM, 64, 38, 11, phase=0.05)

    # --- ribbon banner ----------------------------------------------------
    cv.polygon([(318, 1652), (150, 1712), (226, 1838), (150, 1932),
                (392, 1886)], ORANGE_D, )                       # left fold
    cv.polygon([(1730, 1652), (1898, 1712), (1822, 1838), (1898, 1932),
                (1656, 1886)], ORANGE_D)                        # right fold
    cv.rounded_rect(288, 1628, 1760, 1868, 58, ORANGE, outline=INK, ow=20)
    cv.rounded_rect(288, 1628, 1760, 1704, 58, (244, 132, 74))
    cv.rect(288, 1670, 1760, 1704, (244, 132, 74))
    for i in range(26):                                         # banner stitches
        x = 356 + i * 53
        cv.thick_line(x, 1658, x + 30, 1658, CREAM, 9)
        cv.thick_line(x, 1838, x + 30, 1838, CREAM, 9)
    sd.sparkle(cv, 392, 1748, 24, MUSTARD)
    sd.sparkle(cv, 1656, 1748, 24, MUSTARD)
    draw_text(cv, "NIGHT SHIFT", CX, 1750, 142, PAPER, shadow=INK)

    # --- refinement pass --------------------------------------------------
    # Helmet panel seams so the orange dome reads as a riveted shell.
    cv.arc(838, 716, 178, 158, 182, 358, ORANGE_D, 15)
    cv.arc(1210, 716, 178, 158, 182, 358, ORANGE_D, 15)
    cv.ellipse(CX, 566, 74, 34, CREAM, outline=INK, ow=10)
    cv.ellipse(CX, 566, 30, 16, MUSTARD, outline=INK, ow=7)
    # Redraw the crescent crisply over the drifting Z's.
    crescent(cv, 1548, 438, 118, MUSTARD, (24, 62, 112))
    sd.sparkle(cv, 1410, 330, 20, PAPER)
    # Clock badge straddling the banner's top edge so 03:00 stays legible.
    cv.rounded_rect(868, 1546, 1180, 1658, 34, INK, outline=MUSTARD, ow=10)
    for bx in (902, 1146):
        cv.ellipse(bx, 1602, 10, 10, MUSTARD)
    draw_text(cv, "03:00", CX, 1603, 64, MUSTARD)

    # --- output -----------------------------------------------------------
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    sd.save(cv, os.path.join(out_dir, "entry.png"), 1024, 1024)


if __name__ == "__main__":
    main()
