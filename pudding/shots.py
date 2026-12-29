"""shots.py - shot list for Pudding Guy 1999 (data + builders). Imported by render_chunk.py / still.py inside Blender."""
import bpy, sys, os, math, random, re
from mathutils import Vector, Euler
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pghelp import *

FPS = 30

def cyc(f0, poses, step):
    """round-robin schedule [(f0, p0), (f0+step, p1), ...]"""
    return [(f0 + i * step, p) for i, p in enumerate(poses)]

def A(ch, x, y, h, sched, flip=False, move=None, z=0.0, sh=True):
    return dict(ch=ch, x=x, y=y, z=z, h=h, flip=flip, sched=sched, move=move, sh=sh)

# =====================================================================================
# SHOT DATA
# =====================================================================================
SHOTS = []

def shot(**kw):
    SHOTS.append(kw); return kw

# ---- S1 market hook: 0.00-4.94 s, global frames 1..148
shot(id="S1", set="market", f0=1, f1=148,
     cam=dict(loc=(0.26, -7.6, 1.68), tgt=(0.26, 0.6, 0.52), lens=37.5, push=0.0011, keys=[]),
     actors=[
         A("engineer", -0.50, 0.20, 2.02, [(0, "toss1"), (5, "toss2"), (9, "toss1"), (14, "toss2"), (18, "toss1"), (23, "toss2"), (27, "toss1"), (32, "toss2"), (36, "toss1"), (41, "toss2"), (45, "toss1"), (50, "toss2"), (54, "toss1"), (59, "toss2"), (63, "toss1"), (68, "toss2"), (74, "hold"), (82, "hold_l"), (88, "toss1"), (92, "toss2"), (96, "hold"), (102, "hold_l"), (107, "shrug"), (114, "hold"), (120, "hold_l"), (126, "shrug"), (132, "proud"), (138, "hold"), (143, "toss1")]),
         A("cashier", 1.08, -0.35, 1.90, [(0, "flat"), (8, "flat2"), (16, "flat"), (24, "flat2"), (32, "flat"), (40, "flat2"), (48, "flat"), (56, "flat2"), (64, "flat"), (72, "flat2"), (80, "flat"), (88, "flat2"), (96, "flat"), (104, "flat2"), (112, "flat"), (120, "flat2"), (128, "flat"), (134, "point_r"), (142, "flat"), (146, "flat2")]),
     ])

# ---- S2 market "1999 / ten branches": 4.94-9.50 s, global 149..285 (137 f)
shot(id="S2", set="market", f0=149, f1=285,
     cam=dict(loc=(0.30, -6.9, 1.66), tgt=(0.30, 0.6, 0.68), lens=32.5, push=0.0011,
              keys=[(2, (0.30, -6.9, 1.66), (0.30, 0.6, 0.68), 32.5),
                    (28, (0.27, -6.3, 1.66), (0.27, 0.6, 0.72), 34.5),
                    (46, (0.27, -6.3, 1.66), (0.27, 0.6, 0.72), 34.5),
                    (76, (0.38, -6.3, 1.66), (0.40, 0.6, 0.72), 34.5),
                    (96, (0.38, -6.3, 1.66), (0.40, 0.6, 0.72), 34.5),
                    (122, (0.44, -6.0, 1.66), (0.46, 0.6, 0.74), 35.5)]),
     actors=[
         A("engineer", -0.68, 0.20, 2.02, [(0, "walk1"), (9, "walk2"), (18, "walk1"), (27, "walk2"), (36, "walk1"), (45, "walk2"), (54, "walk1"), (63, "walk2"), (72, "walk1"), (81, "walk2"), (88, "walk1"), (94, "walk2"), (100, "point_r"), (108, "proud2"), (116, "point_r2"), (124, "proud"), (131, "hold")]),
         A("cashier", 1.24, 0.45, 1.90, [(0, "idle"), (8, "idle2"), (16, "hold_l"), (21, "hold"), (26, "flat"), (34, "flat2"), (42, "question"), (50, "hold_l"), (58, "flat"), (66, "question"), (74, "shock"), (82, "flat"), (90, "idle2"), (98, "hold"), (106, "flat2"), (111, "question"), (116, "idle"), (124, "question"), (132, "hold")]),
     ])

# ---- S3 market clearing shelves: 9.50-11.86 s, global 286..356 (71 f)
shot(id="S3", set="market", f0=286, f1=356,
     cam=dict(loc=(-0.35, -2.7, 1.62), tgt=(0.12, 2.3, 0.80), lens=30.0, push=0.0011,
              keys=[(6, (-0.35, -2.7, 1.62), (0.12, 2.3, 0.80), 30.0),
                    (30, (0.10, -2.7, 1.62), (0.55, 2.3, 0.84), 31.0),
                    (44, (0.10, -2.7, 1.62), (0.55, 2.3, 0.84), 31.0),
                    (64, (0.28, -2.5, 1.62), (0.62, 2.3, 0.90), 32.0)]),
     actors=[
         A("engineer", 0.15, 2.30, 2.00, [(0, "sweep2"), (8, "sweep1"), (16, "sweep2"), (24, "sweep1"), (32, "sweep2"), (40, "sweep1"), (48, "sweep2"), (54, "sweep1"), (60, "proud"), (64, "proud2"), (68, "proud")]),
     ])

# ---- S4 garage: 11.86-14.18 s, global 357..425 (69 f)
shot(id="S4", set="garage", f0=357, f1=425,
     cam=dict(loc=(0.10, -6.6, 1.72), tgt=(0.25, 0.7, 0.45), lens=27.0, push=0.0011,
              keys=[(3, (0.10, -6.6, 1.72), (0.25, 0.7, 0.45), 27.0),
                    (42, (0.16, -6.4, 1.45), (0.30, 0.8, 1.92), 27.6)]),
     actors=[
         A("engineer", -0.45, 0.45, 2.02, [(0, "proud"), (8, "proud2"), (16, "push"), (24, "proud"), (32, "push2"), (40, "proud"), (48, "proud2"), (54, "cheer"), (60, "cheer2"), (66, "proud2")]),
     ])

# ---- S5 checkout question: 14.18-17.42 s, global 426..523 (98 f)
shot(id="S5", set="checkout", f0=426, f1=523,
     cam=dict(loc=(0.0, -4.3, 1.74), tgt=(0.0, 0.85, 1.02), lens=24.5, push=0.0011,
              keys=[(16, (0.0, -4.3, 1.74), (0.0, 0.85, 1.02), 24.5),
                    (44, (0.16, -4.0, 1.74), (0.20, 0.85, 1.06), 26.0),
                    (60, (0.16, -4.0, 1.74), (0.20, 0.85, 1.06), 26.0),
                    (84, (0.04, -4.1, 1.74), (0.04, 0.85, 1.08), 26.5)]),
     actors=[
         A("cashier", 0.55, 0.85, 1.92, [(0, "idle2"), (8, "talk1"), (16, "talk2"), (24, "talk3"), (32, "talk2"), (40, "talk1"), (46, "question"), (54, "talk3"), (62, "question"), (70, "shrug"), (78, "talk2"), (86, "question"), (92, "hold")]),
         A("engineer", -0.55, 0.82, 2.00, [(0, "idle"), (6, "idle2"), (12, "idle3"), (18, "idle"), (24, "flat"), (32, "flat2"), (40, "idle2"), (46, "flat"), (54, "flat2"), (60, "idle"), (66, "idle3"), (70, "shock"), (76, "shock2"), (80, "flat"), (86, "flat2")]),
     ])

# ---- S6 checkout cold reply: 17.42-20.48 s, global 524..614 (91 f)
shot(id="S6", set="checkout", f0=524, f1=614,
     cam=dict(loc=(0.0, -4.05, 1.74), tgt=(-0.04, 0.85, 1.06), lens=26.5, push=0.0011,
              keys=[(8, (0.0, -4.05, 1.74), (-0.04, 0.85, 1.06), 26.5),
                    (34, (-0.18, -3.78, 1.74), (-0.22, 0.85, 1.12), 28.5),
                    (52, (-0.18, -3.78, 1.74), (-0.22, 0.85, 1.12), 28.5),
                    (76, (0.12, -3.95, 1.74), (0.18, 0.85, 1.08), 28.5)]),
     actors=[
         A("engineer", -0.55, 0.82, 2.00, [(0, "flat"), (6, "flat2"), (12, "flat"), (18, "flat2"), (24, "flat"), (30, "flat2"), (36, "flat"), (42, "flat2"), (48, "flat"), (54, "flat2"), (60, "flat"), (66, "flat2"), (72, "flat"), (78, "flat2"), (84, "flat")]),
         A("cashier", 0.55, 0.85, 1.92, [(0, "question"), (6, "idle2"), (12, "hold"), (18, "question"), (24, "idle"), (30, "hold"), (36, "question"), (42, "idle2"), (48, "hold_l"), (54, "question"), (60, "hold"), (64, "shock"), (70, "shock2"), (76, "shock"), (82, "shock2"), (88, "shock")]),
     ])

# ---- S7 office staff laugh + name: 20.48-24.54 s, global 615..736 (122 f)
shot(id="S7", set="office", f0=615, f1=736,
     cam=dict(loc=(-1.72, -5.3, 1.70), tgt=(-1.72, 0.9, 1.14), lens=26.0, push=0.0011,
              keys=[(4, (-1.72, -5.3, 1.70), (-1.72, 0.9, 1.14), 26.0),
                    (18, (-1.98, -4.75, 1.70), (-1.98, 0.9, 1.20), 28.0),
                    (42, (-1.98, -4.75, 1.70), (-1.98, 0.9, 1.20), 28.0),
                    (64, (-1.55, -5.1, 1.70), (-1.50, 0.9, 1.20), 27.5),
                    (88, (-1.55, -5.1, 1.70), (-1.50, 0.9, 1.20), 27.5),
                    (108, (-0.95, -4.9, 1.70), (-0.82, 0.88, 1.22), 29.0)]),
     actors=[
         A("staff1", -2.88, 0.92, 1.86, [(0, "laugh1"), (5, "laugh2"), (10, "laugh3"), (15, "laugh1"), (20, "laugh2"), (25, "laugh3"), (30, "laugh1"), (35, "laugh2"), (40, "laugh3"), (45, "laugh1"), (50, "laugh2"), (55, "laugh3"), (60, "laugh1"), (66, "laugh2"), (72, "idle2"), (80, "talk2"), (90, "idle"), (96, "shock"), (104, "shock"), (112, "idle"), (120, "shock")]),
         A("staff2", -2.08, 0.95, 1.80, [(0, "laugh2"), (5, "laugh3"), (10, "laugh1"), (15, "laugh2"), (20, "laugh3"), (25, "laugh1"), (30, "laugh2"), (35, "laugh3"), (40, "laugh1"), (45, "laugh2"), (50, "laugh3"), (55, "laugh1"), (60, "laugh2"), (66, "laugh3"), (72, "idle"), (80, "talk1"), (90, "idle2"), (99, "shock"), (107, "shock"), (114, "idle"), (120, "shock")]),
         A("staff3", -1.28, 0.92, 1.94, [(0, "laugh3"), (5, "laugh1"), (10, "laugh2"), (15, "laugh3"), (20, "laugh1"), (25, "laugh2"), (30, "laugh3"), (35, "laugh1"), (40, "laugh2"), (45, "laugh3"), (50, "laugh1"), (55, "laugh2"), (60, "laugh3"), (66, "laugh1"), (72, "idle"), (77, "idle2"), (82, "talk2"), (88, "idle"), (94, "shock"), (100, "shock2"), (106, "shock"), (112, "shock2"), (118, "shock")]),
         A("engineer", -0.50, 0.55, 2.00, [(0, "flat"), (8, "flat2"), (16, "flat"), (24, "flat2"), (32, "proud"), (40, "proud2"), (48, "flat"), (56, "flat2"), (64, "proud"), (72, "proud2"), (78, "flat"), (86, "wait"), (94, "point_r"), (102, "point_r2"), (110, "wait"), (118, "proud")]),
     ])

# ---- S8 office "why pay $3,100": 24.54-28.50 s, global 737..855 (119 f)
shot(id="S8", set="office", f0=737, f1=855,
     cam=dict(loc=(0.0, -4.5, 1.68), tgt=(0.03, 0.85, 0.98), lens=26.5, push=0.0011,
              keys=[(8, (0.0, -4.5, 1.68), (0.03, 0.85, 0.98), 26.5),
                    (30, (-0.24, -4.25, 1.68), (-0.28, 0.85, 1.04), 28.0),
                    (60, (-0.24, -4.25, 1.68), (-0.28, 0.85, 1.04), 28.0),
                    (86, (0.10, -4.45, 1.68), (0.10, 0.85, 1.06), 27.5)]),
     actors=[
         A("engineer", -0.55, 0.75, 2.02, [(0, "hold_receipt"), (6, "hold_receipt2"), (12, "hold_receipt"), (18, "hold_receipt2"), (24, "hold_receipt"), (30, "hold_receipt2"), (36, "hold_receipt"), (42, "hold_receipt2"), (48, "hold_receipt"), (54, "hold_receipt2"), (60, "hold_receipt"), (66, "hold_receipt2"), (72, "shrug"), (78, "hold_receipt"), (84, "hold_receipt2"), (90, "wait"), (96, "hold_receipt"), (102, "hold_receipt2"), (108, "hold_receipt"), (114, "hold_receipt2")]),
         A("staff2", 0.55, 0.95, 1.84, [(0, "idle"), (6, "idle2"), (12, "idle3"), (18, "idle"), (24, "shock"), (28, "shock2"), (32, "talk1"), (38, "talk2"), (44, "talk1"), (48, "talk2"), (52, "shrug"), (58, "idle"), (64, "idle2"), (70, "point_r"), (76, "shrug"), (82, "idle"), (88, "shock"), (92, "shock2"), (98, "idle"), (104, "shrug"), (110, "idle2")]),
     ])

# ---- S9 office whiteboard offer: 28.50-34.00 s, global 856..1021 (166 f)
shot(id="S9", set="office", f0=856, f1=1021,
     cam=dict(loc=(2.02, -4.9, 1.62), tgt=(2.05, 2.4, 1.00), lens=25.5, push=0.0011,
              keys=[(6, (2.02, -4.9, 1.62), (2.05, 2.4, 1.00), 25.5),
                    (28, (1.98, -4.75, 1.62), (2.02, 2.4, 1.04), 26.5),
                    (48, (1.98, -4.75, 1.62), (2.02, 2.4, 1.04), 26.5),
                    (72, (2.10, -4.62, 1.63), (2.14, 2.4, 1.06), 27.3),
                    (92, (2.10, -4.62, 1.63), (2.14, 2.4, 1.06), 27.3),
                    (116, (2.18, -4.55, 1.64), (2.22, 2.45, 1.08), 28.2)]),
     actors=[
         A("engineer", 1.02, 2.30, 2.00, [(0, "point_r"), (8, "hold_barcode"), (16, "point_r2"), (24, "hold_barcode"), (32, "point_r"), (40, "proud"), (48, "hold_barcode"), (56, "point_r2"), (62, "proud2"), (68, "cheer"), (76, "hold_barcode"), (84, "proud"), (92, "point_r"), (100, "cheer2"), (108, "proud2"), (118, "hold_barcode"), (126, "cheer"), (134, "proud"), (142, "cheer2"), (150, "point_r"), (158, "proud")]),
         A("staff1", 3.28, 2.35, 1.88, [(0, "idle"), (7, "idle2"), (14, "point_l"), (21, "idle"), (28, "talk1"), (35, "point_l"), (42, "proud"), (49, "talk2"), (56, "point_l"), (63, "idle2"), (70, "proud2"), (77, "cheer"), (84, "idle"), (91, "point_l"), (98, "talk1"), (105, "cheer2"), (112, "proud"), (119, "wait"), (126, "cheer"), (133, "wait"), (140, "proud2"), (148, "cheer2"), (156, "wait")]),
     ])

# ---- S10a checkout counting: 34.00-38.76 s, global 1022..1163 (142 f)
shot(id="S10a", set="checkout", f0=1022, f1=1163,
     cam=dict(loc=(0.10, -4.15, 1.74), tgt=(0.12, 0.85, 1.02), lens=24.5, push=0.0011,
              keys=[(16, (0.10, -4.15, 1.74), (0.12, 0.85, 1.02), 24.5),
                    (42, (0.20, -3.86, 1.74), (0.24, 0.85, 1.04), 26.0),
                    (100, (0.20, -3.86, 1.74), (0.24, 0.85, 1.04), 26.0),
                    (122, (0.22, -3.9, 1.74), (0.26, 0.85, 1.10), 26.5)]),
     actors=[
         A("engineer", -0.55, 0.82, 2.00, [(0, "count"), (8, "count2"), (17, "count"), (26, "count2"), (35, "count"), (44, "count2"), (53, "count"), (62, "count2"), (71, "count"), (80, "count2"), (89, "count"), (98, "count2"), (107, "count"), (116, "count2"), (126, "proud"), (134, "hold_l")]),
         A("cashier", 0.58, 0.85, 1.92, [(0, "idle2"), (6, "idle"), (12, "count"), (20, "count2"), (28, "count"), (36, "count2"), (44, "count"), (52, "count2"), (60, "count"), (66, "question"), (72, "hold"), (78, "count2"), (84, "count"), (90, "question"), (96, "hold"), (102, "question"), (108, "shock"), (114, "shock2"), (120, "shock"), (126, "question"), (132, "hold"), (138, "question")]),
     ])

# ---- S10b checkout ticket tower: 38.76-41.42 s, global 1164..1243 (80 f)
shot(id="S10b", set="checkout", f0=1164, f1=1243,
     cam=dict(loc=(0.10, -4.1, 1.55), tgt=(0.10, 0.85, 1.22), lens=25.5, push=0.0011,
              keys=[(6, (0.10, -4.1, 1.55), (0.10, 0.85, 1.22), 25.5),
                    (32, (0.10, -4.0, 1.42), (0.10, 0.85, 1.62), 26.5)]),
     actors=[
         A("engineer", -0.50, 0.82, 2.00, [(0, "hold"), (8, "proud"), (16, "hold_l"), (24, "proud2"), (32, "hold"), (40, "proud"), (48, "cheer"), (56, "proud2"), (64, "cheer2"), (72, "hold_l")]),
         A("cashier", 0.64, 0.85, 1.92, [(0, "shock"), (6, "shock2"), (14, "hold"), (24, "shock"), (34, "question"), (44, "shock2"), (54, "shock"), (62, "shrug"), (70, "shock2"), (76, "hold_l")]),
     ])

# ---- S11 office problem: 41.42-44.92 s, global 1244..1348 (105 f)
shot(id="S11", set="office", f0=1244, f1=1348,
     cam=dict(loc=(-2.02, -4.3, 1.68), tgt=(-2.02, 0.95, 0.98), lens=25.8, push=0.0011,
              keys=[(10, (-2.02, -4.3, 1.68), (-2.02, 0.95, 0.98), 25.8),
                    (34, (-2.32, -4.0, 1.68), (-2.34, 0.95, 1.02), 27.5),
                    (54, (-2.32, -4.0, 1.68), (-2.34, 0.95, 1.02), 27.5),
                    (74, (-2.12, -4.15, 1.68), (-2.08, 0.95, 1.04), 26.5)]),
     actors=[
         A("engineer", -2.55, 0.95, 1.95, [(0, "flat"), (8, "count"), (16, "cut1"), (21, "cut2"), (26, "cut1"), (32, "cut2"), (38, "flat2"), (46, "cut1"), (52, "panic1"), (60, "panic2"), (68, "panic3"), (76, "panic1"), (84, "panic2"), (92, "panic3"), (100, "panic2")]),
         A("staff2", -1.42, 0.95, 1.84, [(0, "idle"), (8, "idle2"), (15, "shock"), (22, "idle"), (28, "shock2"), (34, "idle2"), (40, "talk1"), (46, "shock"), (52, "talk2"), (58, "idle"), (64, "shock2"), (70, "idle2"), (76, "talk1"), (82, "shock"), (88, "talk2"), (94, "shock2"), (100, "shock")]),
     ])

# ---- S12 charity: 44.92-50.00 s, global 1349..1500 (152 f)
shot(id="S12", set="charity", f0=1349, f1=1500,
     cam=dict(loc=(0.12, -5.4, 1.86), tgt=(0.15, 1.0, 1.00), lens=27.5, push=0.0011,
              keys=[(30, (0.12, -5.4, 1.86), (0.15, 1.0, 1.00), 27.5),
                    (56, (0.20, -5.25, 1.86), (0.22, 1.0, 1.03), 28.8),
                    (86, (0.20, -5.25, 1.86), (0.22, 1.0, 1.03), 28.8),
                    (110, (0.16, -5.15, 1.86), (0.18, 1.0, 1.05), 29.6)]),
     actors=[
         A("engineer", -0.55, 1.05, 1.95, [(0, "proud"), (8, "handover"), (16, "proud2"), (24, "handover"), (32, "proud"), (40, "handover"), (48, "proud2"), (56, "handover"), (64, "point_r"), (72, "proud"), (80, "cheer"), (88, "proud2"), (96, "handover"), (104, "cheer"), (112, "proud2"), (120, "cheer2"), (128, "proud"), (136, "cheer"), (142, "handover"), (147, "proud")]),
         A("charity1", 0.25, 1.05, 1.86, [(0, "idle"), (8, "idle2"), (16, "handover"), (24, "proud"), (32, "cut1"), (38, "cut2"), (44, "cut1"), (50, "cut2"), (56, "cut1"), (62, "cut2"), (68, "cut1"), (74, "cut2"), (80, "cheer"), (86, "proud"), (92, "cheer2"), (98, "cut1"), (104, "cut2"), (110, "cheer"), (116, "cheer2"), (122, "proud"), (128, "proud2"), (134, "cheer"), (140, "proud"), (146, "laugh1")]),
         A("charity2", 1.05, 1.05, 1.90, [(0, "idle2"), (8, "idle"), (16, "handover"), (24, "proud2"), (30, "cut1"), (36, "cut2"), (42, "cut1"), (48, "cut2"), (54, "cut1"), (60, "cut2"), (66, "cut1"), (72, "cut2"), (78, "cut1"), (84, "cheer"), (90, "proud"), (96, "cut2"), (102, "cut1"), (108, "cut2"), (114, "cheer"), (120, "cheer2"), (126, "proud"), (132, "proud2"), (138, "cheer"), (144, "cheer2"), (150, "cheer")]),
     ])

# ---- S13 market payoff + loop: 50.00-54.29 s, global 1501..1629 (129 f)
shot(id="S13", set="market", f0=1501, f1=1629,
     cam=dict(loc=(0.26, -7.6, 1.68), tgt=(0.26, 0.6, 0.52), lens=33.5, push=0.0011,
              keys=[(0, (0.26, -7.6, 1.68), (0.26, 0.6, 0.54), 33.5),
                    (10, (0.04, -7.0, 1.68), (0.05, 0.6, 0.62), 39.5),
                    (32, (0.04, -7.0, 1.68), (0.05, 0.6, 0.62), 38.4),
                    (48, (0.04, -7.0, 1.68), (0.05, 0.6, 0.62), 38.4),
                    (80, (0.26, -7.6, 1.68), (0.26, 0.6, 0.60), 33.4),
                    (128, (0.26, -7.6, 1.68), (0.26, 0.6, 0.52), 32.56)]),
     actors=[
         A("engineer", -0.50, 0.20, 2.02, [(0, "hold_ticket"), (8, "hold_ticket2"), (16, "cheer"), (24, "hold_ticket"), (32, "hold_ticket2"), (40, "cheer2"), (48, "hold_ticket"), (56, "proud"), (64, "hold"), (72, "hold_l"), (80, "proud"), (86, "proud2"), (92, "toss1"), (97, "toss2"), (102, "toss1"), (107, "toss2"), (112, "toss1"), (117, "toss2"), (122, "toss1"), (126, "toss1")]),
         A("cashier", 1.08, -0.35, 1.90, [(0, "laugh1"), (8, "cheer"), (16, "cheer2"), (24, "laugh1"), (32, "cheer"), (40, "cheer2"), (48, "laugh1"), (56, "proud"), (64, "proud2"), (72, "laugh1"), (80, "proud"), (86, "flat"), (92, "flat2"), (100, "flat"), (108, "flat2"), (116, "flat"), (122, "flat2"), (126, "flat")]),
     ])

SHOT_BY_ID = {s["id"]: s for s in SHOTS}

# =====================================================================================
# BUILDING
# =====================================================================================
def ev_cam(cam, f):
    """Camera state (loc, tgt, lens) at local frame f: smoothstep between keys, then slow push on the lens."""
    keys = sorted(cam.get("keys") or [(0, cam["loc"], cam["tgt"], cam["lens"])], key=lambda k: k[0])
    loc0, tgt0, lens0 = cam["loc"], cam["tgt"], cam["lens"]
    if f <= keys[0][0]:
        loc, tgt, lens = keys[0][1], keys[0][2], keys[0][3]
    elif f >= keys[-1][0]:
        loc, tgt, lens = keys[-1][1], keys[-1][2], keys[-1][3]
    else:
        loc = tgt = None; lens = None
        for a, b in zip(keys, keys[1:]):
            if a[0] <= f <= b[0]:
                u = (f - a[0]) / float(b[0] - a[0]); u = u * u * (3 - 2 * u)
                loc = tuple(a[1][i] + (b[1][i] - a[1][i]) * u for i in range(3))
                tgt = tuple(a[2][i] + (b[2][i] - a[2][i]) * u for i in range(3))
                lens = a[3] + (b[3] - a[3]) * u
                break
    lens = lens * math.exp(cam.get("push", 0.0) * f)
    return loc, tgt, lens

def add_camera(sc, cam, n):
    c0 = make_camera("cam", cam["loc"], cam["tgt"], cam["lens"])
    cd = c0.data
    for f in range(n):
        loc, tgt, lens = ev_cam(cam, f)
        c0.location = loc; set_cam_look(c0, tgt); cd.lens = lens
        c0.keyframe_insert("location", frame=f); c0.keyframe_insert("rotation_euler", frame=f)
        cd.keyframe_insert("lens", frame=f)
    for fc in fcurves_of(c0) + fcurves_of(cd):
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    sc.camera = c0
    return c0

def interp_keys(f, keys):
    """keys [(frame, x, y)] smoothstep -> (x,y)"""
    if f <= keys[0][0]: return keys[0][1], keys[0][2]
    if f >= keys[-1][0]: return keys[-1][1], keys[-1][2]
    for a, b in zip(keys, keys[1:]):
        if a[0] <= f <= b[0]:
            u = (f - a[0]) / float(max(1, b[0] - a[0])); u = u * u * (3 - 2 * u)
            return a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u
    return keys[-1][1], keys[-1][2]

def add_actor(sc, spec, n, coll=None):
    ch = spec["ch"]; x = spec["x"]; y = spec["y"]; z = spec.get("z", 0.0); h = spec["h"]
    sched = spec["sched"]; poses = sorted(set(p for _, p in sched))
    mpp = char_mpp(ch, h)
    planes = {}
    for p in poses:
        key = "%s_%s" % (ch, p)
        ob = add_card(key, x, y, z, mpp, name="p2d_%s_%s" % (ch, p), cards_dir=CARDS, collections=coll, em=0.36, tl=0.24, kd=0.95)
        ob["char"] = ch; ob["personaje"] = ch
        if spec.get("flip"): ob.scale.x = -ob.scale.x
        planes[p] = ob
    swap_pose(planes, sched)
    sh = contact_shadow(sc, x, y, z, rx=0.20 * h, ry=0.075 * h, strength=0.85, c=coll)
    if spec.get("move"):
        mkeys = spec["move"]
        for f in range(n):
            nx, ny = interp_keys(f, mkeys)
            if abs(nx - x) < 1e-6 and abs(ny - y) < 1e-6 and f not in (0, mkeys[0][0], mkeys[-1][0]): continue
            dx, dy = nx - x, ny - y
            for ob in list(planes.values()) + [sh]:
                ob.location.x = ob["bx"] + dx if "bx" in ob else (ob.location.x)
            # store base once
        # simpler: apply after computing bases
    return planes, sh, mpp

def build_actor_planes(sc, spec, n, coll):
    ch = spec["ch"]; x = spec["x"]; y = spec["y"]; z = spec.get("z", 0.0); h = spec["h"]
    sched = spec["sched"]; poses = sorted(set(p for _, p in sched))
    mpp = char_mpp(ch, h)
    planes = {}
    for p in poses:
        key = "%s_%s" % (ch, p)
        ob = add_card(key, x, y, z, mpp, name="p2d_%s_%s" % (ch, p), cards_dir=CARDS, collections=coll, em=0.36, tl=0.24, kd=0.95)
        ob["char"] = ch; ob["personaje"] = ch; ob["bx"] = x; ob["by"] = y; ob["bz"] = z
        if spec.get("flip"): ob.scale.x = -ob.scale.x
        planes[p] = ob
    swap_pose(planes, sched)
    sh = contact_shadow(sc, x, y, z, rx=0.20 * h, ry=0.075 * h, strength=0.85, c=coll)
    sh["bx"] = x; sh["by"] = y; sh["bz"] = sh.location.z
    if spec.get("move"):
        mkeys = spec["move"]
        for ob in list(planes.values()) + [sh]:
            bx, by, bz = ob["bx"], ob["by"], ob["bz"]
            for f in range(n):
                nx, ny = interp_keys(f, mkeys)
                ob.location = (bx + (nx - x), by + (ny - y), bz)
                ob.keyframe_insert("location", frame=f)
            for fc in fcurves_of(ob):
                if fc.data_path == "location":
                    for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    return planes

# ---------------------------------------------------------------- prop helpers
def mat_set():
    return dict(
        gold=mat_paint("pg_gold", "#FFC83A", rough=0.35, noise=0.03, scale=6, metal=0.35, emit=0.18, emit_col="#FFB020"),
        cream=mat_paint("pg_cream", "#FFF1C8", rough=0.45, noise=0.02, scale=6, emit=0.30, emit_col="#FFE2A0"),
        plate=mat_paint("pg_plate", "#3A1E1C", rough=0.5, noise=0.04, scale=6, emit=0.08, emit_col="#3A1E1C"),
        teal=mat_paint("pg_teal", "#1F7A82", rough=0.45, noise=0.04, scale=6, emit=0.10, emit_col="#1F7A82"),
        red=mat_paint("pg_red", "#C43B32", rough=0.45, noise=0.04, scale=6, emit=0.12, emit_col="#C43B32"),
        green=mat_paint("pg_green", "#2E9A5A", rough=0.45, noise=0.04, scale=6, emit=0.12, emit_col="#2E9A5A"),
        white=mat_paint("pg_white", "#FBF4E2", rough=0.6, noise=0.03, scale=8),
        ink=mat_paint("pg_ink", "#1E1A22", rough=0.6, noise=0.0),
        paper=mat_paint("pg_paper", "#F6ECD4", rough=0.65, noise=0.03, scale=8),
    )

def sign(name, body, loc, size, mt, coll, bg="plate", txt="cream", rot_z=0.0, pad_x=0.14, pad_z=0.08, plate=True):
    x, y, z = loc
    w = max(0.34, size * 0.60 * len(body) + 2 * pad_x); h = size * 1.18 + 2 * pad_z
    objs = []
    if plate:
        pl = box(name + "_pl", (x, y + 0.05, z), (w, 0.06, h), mt[bg], bevel=0.025, c=coll)
        objs.append(pl)
    tx = text(name + "_tx", body, (x, y, z - size * 0.03), size, mt[txt], rot=(math.pi / 2, 0, 0), extrude=0.03, c=coll)
    if rot_z:
        for o in objs + [tx]:
            o.rotation_euler.rotate(Euler((0, 0, rot_z)))
    objs.append(tx)
    return objs

def free_cup(sc, coll, name, mt_cup, mt_lid, mt_band, r=0.085, h=0.13):
    """Cup built at origin; returns Group."""
    objs = [
        cyl(name, (0, 0, h * 0.5), r * 0.8, h, mt_cup, r2=r, verts=12, c=coll),
        cyl(name + "_b", (0, 0, h * 0.48), r * 0.93, h * 0.36, mt_band, r2=r * 1.02, verts=12, c=coll),
        cyl(name + "_l", (0, 0, h * 0.99), r * 1.04, h * 0.08, mt_lid, verts=14, c=coll),
    ]
    for o in objs: o.visible_shadow = False
    return Group(objs)

def sheet_strip(name, loc, size, mat, coll, rot=(0, 0, 0)):
    return box(name, loc, size, mat, rot=rot, c=coll)

# ---------------------------------------------------------------- per-shot extras
def shift_cart(sc, dx, dy):
    for ob in sc.objects:
        if ob.name.startswith("cart_"):
            ob.location.x += dx; ob.location.y += dy

def extra_S1(sc, sh, n, C, mt):
    """full heap + flying/bouncing cups"""
    C_P = C["objetos"]; shift_cart(sc, 0.44, 0.44)
    layers = heap_layers("heapS1", 0.50, 0.74, 0.56, 1.80, c=C_P, seed=5, spacing=0.20, cup_r=0.10, cup_h=0.14, layer_h=0.128, density=0.88)
    # flying cups: from hand to top of heap, then vanish
    rnd = random.Random(3)
    toss_releases = [(5, "D"), (14, "D"), (23, "D"), (32, "D"), (41, "D"), (50, "D"), (59, "D"), (68, "D"), (92, "D")]
    cups, lids = cup_mats(); band = mat_paint("s1band", "#F2E2C0", rough=0.6, noise=0.05, scale=22)
    for i, (fs, hand) in enumerate(toss_releases):
        g = free_cup(sc, C_P, "flycup%d" % i, cups[i % len(cups)], lids[i % len(lids)], band)
        a = (-0.55 + 0.46, 0.15, 1.66)
        b = (0.50 + rnd.uniform(-0.30, 0.30), 0.72 + rnd.uniform(-0.10, 0.06), 1.80 + rnd.uniform(-0.10, 0.03))
        f1 = fs + 11
        keys = [(fs, a[0], a[1], a[2], 1.0)] + arc_keys(a, b, fs, f1, up=0.55, scale=1.0, fade=2)[1:]
        g.key(keys, hide=(max(0, fs), f1 + 3))
    # two cups that miss and bounce on the floor
    for i, fs in enumerate((97, 114)):
        g = free_cup(sc, C_P, "bouncecup%d" % i, cups[(i + 2) % len(cups)], lids[i % len(lids)], band)
        a = (-0.12, 0.1, 1.72); b = (0.92 + 0.12 * i, -0.25, 0.02); f1 = fs + 10
        keys = [(fs, a[0], a[1], a[2], 1.0)]
        for f in range(fs + 1, f1 + 1):
            u = (f - fs) / float(f1 - fs)
            keys.append((f, a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + 0.45 * 4 * u * (1 - u) + (b[2] - a[2]) * u * u, 1.0))
        # bounce off: second small hop to the right, rolling out
        bp = keys[-1]
        keys += [(f1 + 4, bp[1] + 0.22, bp[2] - 0.1, 0.26, 1.0), (f1 + 9, bp[1] + 0.42, bp[2] - 0.2, 0.02, 1.0), (f1 + 12, bp[1] + 0.5, bp[2] - 0.25, 0.0, 0.001)]
        g.key(keys, hide=(max(0, fs), f1 + 13))

def extra_S2(sc, sh, n, C, mt):
    C_FX = C["fx"]; shift_cart(sc, 0.54, 1.43)
    s10 = sign("s2_10", "10 BRANCHES", (0.56, 0.95, 2.02), 0.22, mt, C_FX, bg="teal", txt="gold")
    pop(s10, 98, dur=8)
    sOPEN = sign("s2_open", "OPEN", (-0.58, 0.95, 2.06), 0.22, mt, C_FX, bg="green", txt="cream")
    pop(sOPEN, 144, dur=8)

def extra_S3(sc, sh, n, C, mt):
    C_P = C["objetos"]; sc_ = sc
    # clear shelf rows at sweep frames (row index -> frame)
    clear_back = {4: 14, 3: 22, 2: 34, 1: 46, 0: 56}
    clear_side = {4: 22, 3: 34, 2: 46, 1: 56, 0: 60}
    pat_bc = re.compile(r"^prod_BC_(\d)_\d+")
    pat_side = re.compile(r"^prod_([LR])_(\d)_\d+")
    for ob in list(sc_.objects):
        m = pat_bc.match(ob.name)
        if m:
            li = int(m.group(1)); fr = clear_back.get(li)
            if fr is not None:
                ob.hide_render = False; ob.keyframe_insert("hide_render", frame=fr - 1)
                ob.hide_render = True; ob.keyframe_insert("hide_render", frame=fr)
                const_interp(ob, "hide_")
            continue
        m = pat_side.match(ob.name)
        if m:
            li = int(m.group(2)); fr = clear_side.get(li)
            if fr is not None:
                ob.hide_render = False; ob.keyframe_insert("hide_render", frame=fr - 1)
                ob.hide_render = True; ob.keyframe_insert("hide_render", frame=fr)
                const_interp(ob, "hide_")
    # flying cups from shelves to the right (into the cart off-screen)
    cups, lids = cup_mats(); band = mat_paint("s3band", "#F2E2C0", rough=0.6, noise=0.05, scale=22)
    rnd = random.Random(9); k = 0
    for (fr, starts) in ((15, [(-1.0, 4.15, 2.55), (-0.4, 4.15, 2.55), (0.7, 4.15, 2.55), (-0.7, 4.15, 2.0), (0.5, 4.15, 2.0)]),
                         (35, [(-0.9, 4.15, 1.55), (-0.2, 4.15, 1.55), (0.8, 4.15, 1.55), (0.3, 4.15, 2.55), (-0.5, 4.15, 2.6)]),
                         (48, [(-0.6, 4.15, 3.0), (0.4, 4.15, 3.0), (-0.1, 4.15, 2.1), (0.9, 4.15, 2.1), (0.2, 4.15, 1.55)])):
        for (sx, sy, sz) in starts:
            g = free_cup(sc, C_P, "s3fly%d" % k, cups[k % len(cups)], lids[k % len(lids)], band)
            a = (sx, sy, sz); f0 = fr + rnd.randrange(0, 5); f1 = f0 + 13
            b = (2.4 + rnd.uniform(-0.2, 0.4), 1.2 + rnd.uniform(-0.4, 0.5), 0.35 + rnd.uniform(0, 0.3))
            g.key(arc_keys(a, b, f0, f1, up=0.8, scale=1.0, fade=2), hide=(f0, f1 + 3)); k += 1

def extra_S4(sc, sh, n, C, mt):
    pass

def extra_S6(sc, sh, n, C, mt):
    # Y2K badge standing on the counter between them, pops on "2000" (local 59)
    x, y, z = 0.02, 0.66, 1.24
    objs = sign("s6_y2k", "Y2K!", (x, y, z), 0.17, mt, C["fx"], bg="gold", txt="plate", pad_x=0.06, pad_z=0.05)
    pop(objs, 57, dur=7)

def extra_S7(sc, sh, n, C, mt):
    objs = sign("s7_name", "MR. PUDDING", (-0.48, 0.42, 2.34), 0.22, mt, C["fx"], bg="gold", txt="teal")
    pop(objs, 55, dur=8)
    # small cat-call lines? no

def extra_S8(sc, sh, n, C, mt):
    objs = sign("s8_why", "WHY?", (0.06, 0.55, 2.44), 0.40, mt, C["fx"], bg="red", txt="cream", pad_x=0.14, pad_z=0.06)
    pop(objs, 99, dur=8)

def extra_S9(sc, sh, n, C, mt):
    C_FX = C["fx"]
    # barcode card on the whiteboard (y=2.95)
    yb = 2.95
    def barcode_card(name, x, z, w, h, coll, bars=11):
        bg = box(name + "_bg", (x, yb, z), (w, 0.03, h), mt["white"], c=coll)
        grp = [bg]
        for i in range(bars):
            bw = w * (0.35 if i % 3 == 0 else 0.2) / bars * 1.2
            bx = x - w * 0.38 + (i + 0.5) * (w * 0.76 / bars)
            grp.append(box("%s_b%d" % (name, i), (bx, yb - 0.02, z + h * 0.08), (bw, 0.012, h * 0.62), mt["ink"], c=coll))
        return grp
    bc0 = barcode_card("s9_bc0", 1.78, 2.50, 0.60, 0.40, C_FX)
    pop(bc0, 8, dur=8)
    # clones row (smaller)
    for i in range(10):
        cx = 1.42 + i * 0.165
        cg = barcode_card("s9_bc%d" % (i + 1), cx, 2.20, 0.15, 0.19, C_FX, bars=7)
        pop(cg, 40 + i * 3, dur=6, over=1.25)
    x10 = sign("s9_x10", "x10", (2.08, 2.93, 2.50), 0.15, mt, C_FX, bg="teal", txt="gold", pad_x=0.04, pad_z=0.03, plate=False)
    pop(x10, 64, dur=6)
    # golden ticket flying out and landing on the board
    tk = sign("s9_ticket", "1,000 MILES", (2.62, 2.92, 2.56), 0.185, mt, C_FX, bg="gold", txt="plate", pad_x=0.1, pad_z=0.06)
    # pop with a spin: scale pop + move from bc0 side
    base = {o.name: Vector(o.location) for o in tk}
    for o in tk:
        bx, by, bz = base[o.name]
        for fr, dx, dz, s in ((83, -0.55, 0.03, 0.12), (85, -0.42, 0.06, 1.18), (88, -0.20, 0.02, 0.96), (91, -0.08, 0.0, 1.04), (95, 0.0, 0.0, 1.0)):
            o.location = (bx + dx, by, bz + dz); o.keyframe_insert("location", frame=fr)
            o.scale = (s, s, s); o.keyframe_insert("scale", frame=fr)
        o.hide_render = True; o.keyframe_insert("hide_render", frame=82)
        o.hide_render = False; o.keyframe_insert("hide_render", frame=83)
        const_interp(o, "hide_")

def extra_S10a(sc, sh, n, C, mt):
    C_P = C["objetos"]
    cups, lids = cup_mats(); band = mat_paint("s10band", "#F2E2C0", rough=0.6, noise=0.05, scale=22)
    for i in range(10):
        cx = -0.12 + i * 0.10
        g = free_cup(sc, C_P, "rowcup%d" % i, cups[i % len(cups)], lids[(i + 1) % len(lids)], band, r=0.085, h=0.135)
        f = 16 + i * 9
        g.key([(0, cx, -0.09, 1.015, 0.001), (f, cx, -0.09, 1.015, 0.001), (f + 2, cx, -0.09, 1.035, 1.22), (f + 5, cx, -0.09, 1.015, 1.0)], hide=(f, None), interp="LINEAR")
    # 3D math texts
    t1 = sign("s10_mult", "10 x $0.25", (-0.02, 0.55, 2.58), 0.30, mt, C["fx"], bg="plate", txt="cream")
    pop(t1, 40, dur=8)
    t2 = sign("s10_res", "= $2.50", (-0.02, 0.50, 2.20), 0.34, mt, C["fx"], bg="green", txt="gold")
    pop(t2, 102, dur=8)

def extra_S10b(sc, sh, n, C, mt):
    C_FX = C["fx"]
    rnd = random.Random(21)
    # ticket tower on the counter: 23 golden tickets rising taller than the cashier
    for i in range(23):
        z = 1.06 + i * 0.060
        f = 6 + i * 2
        dx = rnd.uniform(-0.035, 0.035); rz = rnd.uniform(-0.10, 0.10)
        objs = [box("s10b_tk%d" % i, (0.04 + dx, 0.02 + rnd.uniform(-0.01, 0.01), z), (0.46, 0.30, 0.05), mt["gold"], rot=(0, 0, rz), bevel=0.02, c=C_FX),
                box("s10b_tk%d_l" % i, (0.04 + dx - 0.10, 0.02 - 0.15, z), (0.2, 0.012, 0.028), mt["plate"], rot=(0, 0, rz), c=C_FX)]
        pop(objs, f, dur=5, over=1.10)
    tk = sign("s10b_top", "1,000 MILES", (0.04, 0.0, 2.44), 0.115, mt, C_FX, bg="gold", txt="plate", pad_x=0.05, pad_z=0.04)

def extra_S11(sc, sh, n, C, mt):
    C_P = C["objetos"]; C_FX = C["fx"]
    # carton piles on the desk (desk top z=0.91)
    boxmats = [mat_paint("s11_box%d" % i, col, rough=0.66, noise=0.09, scale=5) for i, col in enumerate(["#C98A3E", "#B87532", "#D9A154", "#A8673C"])]
    lab = mat_paint("s11_lab", "#F6ECD4", rough=0.65, noise=0.04, scale=5)
    def carton(name, x, y, z, rz):
        box(name, (x, y, z), (0.50, 0.36, 0.36), boxmats[abs(hash(name)) % 4], rot=(0, 0, rz), bevel=0.025, c=C_P)
        box(name + "_lab", (x, y - 0.185, z), (0.28, 0.012, 0.18), lab, rot=(0, 0, rz), c=C_P)
    # left pile
    for i, (dx, dz, rz) in enumerate(((0, 0.18, 0.06), (0.02, 0.54, -0.08), (-0.03, 0.90, 0.10))):
        carton("s11_lbox%d" % i, -3.02 + dx, 0.30, 0.91 + dz, rz)
    # right pile between the two (covers staff2's chest)
    for i, (dx, dz, rz) in enumerate(((0, 0.18, -0.05), (0.03, 0.54, 0.08), (-0.02, 0.90, -0.03))):
        carton("s11_rbox%d" % i, -1.74 + dx, 0.30, 0.91 + dz, rz)
    # calendar on the wall
    cx, cy, cz = -1.20, 3.08, 2.52
    box("s11_cal_bg", (cx, cy, cz), (0.58, 0.06, 0.70), mt["plate"], bevel=0.02, c=C_FX)
    box("s11_cal_head", (cx, cy - 0.04, cz + 0.28), (0.58, 0.03, 0.14), mt["red"], c=C_FX)
    box("s11_cal_face", (cx, cy - 0.035, cz - 0.06), (0.50, 0.03, 0.50), mt["white"], c=C_FX)
    tx = text("s11_cal_tx", "MAY", (cx, cy - 0.06, cz + 0.06), 0.20, mt["red"], rot=(math.pi / 2, 0, 0), extrude=0.01, c=C_FX)
    # flipping pages hinged at their top edge
    for i, f0 in enumerate((20, 52, 84)):
        pg = box("s11_page%d" % i, (cx, cy - 0.08, cz - 0.06), (0.50, 0.012, 0.50), mt["paper"], c=C_FX)
        pg.data.transform(__import__("mathutils").Matrix.Translation((0, 0, -0.25)))
        pg.location.z = cz - 0.06 + 0.25
        for fr, ang in ((f0, 0.0), (f0 + 4, 0.6), (f0 + 8, -2.5)):
            pg.rotation_euler = (ang, 0, 0); pg.keyframe_insert("rotation_euler", frame=fr)
        pg.hide_render = True; pg.keyframe_insert("hide_render", frame=max(0, f0 - 1))
        pg.hide_render = False; pg.keyframe_insert("hide_render", frame=f0)
        pg.hide_render = True; pg.keyframe_insert("hide_render", frame=f0 + 9)
        const_interp(pg, "hide_")
    # the single barcode strip he manages to cut, flutters down
    bx, by, bz = -2.50, -0.18, 1.00
    strip = box("s11_strip", (bx, by, bz), (0.085, 0.012, 0.15), mt["paper"], c=C_FX)
    keys = [(0, bx, by, bz), (24, bx, by, bz)]
    for f in range(25, 62):
        u = (f - 25) / 37.0
        keys.append((f, bx + 0.16 * math.sin(u * 5.0) * (1 - 0.3 * u) + 0.05 * u, by - 0.12 * u, bz + (0.015 - bz) * (u ** 1.6)))
    for (fr, x, y, z) in keys:
        strip.location = (x, y, z); strip.keyframe_insert("location", frame=fr)
    strip.rotation_euler = (0, 0, 0); strip.keyframe_insert("rotation_euler", frame=25)
    strip.rotation_euler = (0.4, 1.4, 0.8); strip.keyframe_insert("rotation_euler", frame=61)
    strip.hide_render = True; strip.keyframe_insert("hide_render", frame=24)
    strip.hide_render = False; strip.keyframe_insert("hide_render", frame=25)
    const_interp(strip, "hide_")

def extra_S12(sc, sh, n, C, mt):
    C_P = C["objetos"]; C_FX = C["fx"]
    # shift the table carton stack to the right so the hand-over area is clear
    for ob in list(sc.objects):
        if ob.name.startswith("ch_tbox"):
            ob.location.x += 0.90
        if ob.name.startswith("ch_paper"):
            ob.location.x += 0.15
    rnd = random.Random(33); k = 0
    for j, f0 in enumerate((34, 40, 46, 52, 58, 64, 70, 76, 82, 88, 96, 104)):
        for rep in range(2):
            x0 = 0.55 + rnd.uniform(-0.25, 0.75); y0 = 0.10 + rnd.uniform(0, 0.1); z0 = 1.24 + rnd.uniform(0, 0.12)
            st = box("s12_strip%d" % k, (x0, y0, z0), (0.07, 0.01, 0.14), mt["paper"], c=C_FX)
            vx = rnd.uniform(-0.15, 0.25); vy = rnd.uniform(-0.25, -0.05)
            keys = []
            for i in range(0, 26, 2):
                u = i / 25.0
                keys.append((f0 + i, x0 + vx * u + 0.05 * math.sin(u * 6.0 + k), y0 + vy * u, z0 + 0.12 * math.sin(min(1.0, u * 3) * math.pi / 2) - 0.30 * u * u - 0.25 * u * u))
            for (fr, x, y, z) in keys:
                st.location = (x, y, z); st.keyframe_insert("location", frame=fr)
            st.rotation_euler = (rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), rnd.uniform(-0.5, 0.5)); st.keyframe_insert("rotation_euler", frame=f0)
            st.rotation_euler = (rnd.uniform(-1.2, 1.2), rnd.uniform(-1.2, 1.2), rnd.uniform(-1.5, 1.5)); st.keyframe_insert("rotation_euler", frame=f0 + 24)
            st.hide_render = True; st.keyframe_insert("hide_render", frame=max(0, f0 - 1))
            st.hide_render = False; st.keyframe_insert("hide_render", frame=f0)
            st.hide_render = True; st.keyframe_insert("hide_render", frame=f0 + 25)
            const_interp(st, "hide_")
            k += 1

def extra_S13(sc, sh, n, C, mt):
    C_P = C["objetos"]; C_FX = C["fx"]; shift_cart(sc, 0.44, 0.44)
    layers = heap_layers("heapS13", 0.50, 0.74, 0.56, 1.80, c=C_P, seed=5, spacing=0.20, cup_r=0.10, cup_h=0.14, layer_h=0.128, density=0.88)
    t1 = sign("s13_miles", "1.25M MILES", (-0.42, 0.38, 2.40), 0.24, mt, C_FX, bg="gold", txt="plate")
    pop(t1, 18, dur=8, hide_at=98)
    t2 = sign("s13_tax", "TAX DEDUCTION", (0.72, 0.30, 2.26), 0.16, mt, C_FX, bg="green", txt="cream")
    pop(t2, 82, dur=8, hide_at=106)

EXTRAS = dict(S1=extra_S1, S2=extra_S2, S3=extra_S3, S4=extra_S4, S6=extra_S6, S7=extra_S7, S8=extra_S8, S9=extra_S9,
              S10a=extra_S10a, S10b=extra_S10b, S11=extra_S11, S12=extra_S12, S13=extra_S13)

def build_shot(sc, sh):
    """Add camera, actors, extras to the currently open scene. Returns n (number of local frames)."""
    n = sh["f1"] - sh["f0"] + 1
    sc.frame_start = 0; sc.frame_end = n - 1
    C = dict(mundo=coll("PG_mundo"), objetos=coll("PG_objetos"), luz=coll("PG_luz"), fx=coll("PG_fx"))
    add_camera(sc, sh["cam"], n)
    for spec in sh["actors"]:
        build_actor_planes(sc, spec, n, C["objetos"])
    ex = EXTRAS.get(sh["id"])
    if ex: ex(sc, sh, n, C, mat_set())
    return n

if __name__ == "__main__":
    # planning print (no bpy needed only when run from blender -b -P shots.py -- plan)
    pass
