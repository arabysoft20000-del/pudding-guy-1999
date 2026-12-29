"""shots.py - shot list for Pudding Guy 1999 (data + builders). Imported by render_chunk.py / still.py inside Blender."""
import bpy, sys, os, math, random, re
from mathutils import Vector, Euler
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pghelp import *

FPS = 30

def cyc(f0, poses, step):
    """round-robin schedule [(f0, p0), (f0+step, p1), ...]"""
    return [(f0 + i * step, p) for i, p in enumerate(poses)]

def A(ch, x, y, h, sched, flip=False, move=None, z=0.0, sh=True, bob=None):
    return dict(ch=ch, x=x, y=y, z=z, h=h, flip=flip, sched=sched, move=move, sh=sh, bob=bob)

# =====================================================================================
# SHOT DATA
# =====================================================================================
SHOTS = []

def shot(**kw):
    SHOTS.append(kw); return kw

# ---- S1a market hook, tight two-shot: 0.00-1.30 s, global frames 1..40 (40 f)
shot(id="S1a", set="market", f0=1, f1=40,
     cam=dict(loc=(0.36, -7.7, 1.7), tgt=(0.36, 0.6, 0.6), lens=46.0, push=0.0003,
              keys=[(-30, (0.36, -7.7, 1.7), (0.36, 0.6, 0.6), 46.0),
                    (48, (0.3, -7.15, 1.62), (0.3, 0.6, 0.42), 35.5)]),
     actors=[
         A("engineer", -0.28, 0.20, 2.02, [(0, "toss1"), (4, "toss2"), (8, "toss1"), (12, "toss2"), (16, "toss1"), (20, "toss2"), (24, "toss1"), (28, "toss2"), (32, "toss1"), (36, "toss2")], bob=(0.05, 0.16, 12, 0)),
         A("cashier", 0.98, -0.35, 1.90, [(0, "shock"), (2, "flat"), (6, "shock2"), (10, "flat"), (14, "question"), (18, "shock"), (22, "flat"), (26, "flat"), (30, "shock2"), (34, "flat"), (38, "question")], bob=(0.03, 0.07, 14, 2)),
     ])

# ---- S1b market hook, wide push-in and cup rain: 1.33-4.94 s, global frames 41..148 (108 f)
shot(id="S1b", set="market", f0=41, f1=148,
     cam=dict(loc=(0.4, -7.8, 1.72), tgt=(0.4, 0.6, 0.22), lens=37.5, push=0.0003,
              keys=[(-50, (0.4, -7.8, 1.72), (0.4, 0.6, 0.22), 37.5),
                    (108, (0.34, -6.9, 1.58), (0.34, 0.6, 0.92), 44.0)]),
     actors=[
         A("engineer", -0.28, 0.20, 2.02, [(0, "toss1"), (4, "toss2"), (8, "toss1"), (12, "toss2"), (16, "toss1"), (20, "toss2"), (24, "toss1"), (28, "toss2"), (32, "toss1"), (36, "toss2"), (40, "toss1"), (44, "toss2"), (48, "toss1"), (52, "toss2"), (56, "toss1"), (60, "toss2"), (64, "toss1"), (68, "toss2"), (72, "toss1"), (76, "toss2"), (80, "toss1"), (84, "toss2"), (88, "toss1"), (92, "toss2"), (96, "toss1"), (100, "toss2"), (104, "toss1")], bob=(0.05, 0.16, 12, 0)),
         A("cashier", 0.98, -0.35, 1.90, [(0, "shock"), (2, "flat"), (6, "shock2"), (10, "flat"), (14, "question"), (18, "shock"), (22, "flat"), (26, "flat"), (30, "shock2"), (34, "flat"), (38, "question"), (42, "shock"), (46, "flat"), (50, "flat"), (54, "shock2"), (58, "flat"), (62, "question"), (66, "shock"), (70, "flat"), (74, "flat"), (78, "shock2"), (82, "flat"), (86, "question"), (90, "shock"), (94, "flat"), (98, "flat"), (102, "shock2"), (106, "flat")], bob=(0.03, 0.07, 14, 2)),
     ])

# ---- S2 market "1999 / ten branches": 4.94-9.50 s, global 149..285 (137 f)
shot(id="S2", set="market", f0=149, f1=285,
     cam=dict(loc=(0.26, -6.9, 1.66), tgt=(0.26, 0.6, 0.7), lens=32.0, push=0.0003,
              keys=[(-8, (0.26, -6.9, 1.66), (0.26, 0.6, 0.7), 32.0),
                    (18, (0.33, -6.7, 1.72), (0.33, 0.6, 0.8), 28.8),
                    (21, (0.33, -6.7, 1.72), (0.33, 0.6, 0.8), 28.8),
                    (47, (0.19, -7.0, 1.6), (0.19, 0.6, 0.65), 32.0),
                    (50, (0.19, -7.0, 1.6), (0.19, 0.6, 0.65), 32.0),
                    (76, (0.33, -6.7, 1.72), (0.33, 0.6, 0.8), 28.8),
                    (79, (0.33, -6.7, 1.72), (0.33, 0.6, 0.8), 28.8),
                    (105, (0.19, -7.0, 1.6), (0.19, 0.6, 0.65), 32.0),
                    (108, (0.19, -7.0, 1.6), (0.19, 0.6, 0.65), 32.0),
                    (134, (0.33, -6.7, 1.72), (0.33, 0.6, 0.8), 28.8)]),
     actors=[
         A("engineer", -0.68, 0.20, 2.02, [(0, "walk1"), (5, "walk2"), (10, "walk1"), (15, "walk2"), (20, "walk1"), (25, "walk2"), (30, "walk1"), (35, "walk2"), (40, "walk1"), (45, "walk2"), (50, "walk1"), (55, "walk2"), (60, "walk1"), (65, "walk2"), (70, "walk1"), (75, "walk2"), (80, "walk1"), (85, "walk2"), (90, "walk1"), (95, "walk2"), (100, "point_r"), (106, "proud2"), (112, "point_r2"), (118, "proud"), (124, "hold"), (130, "proud2")]),
         A("cashier", 1.24, 0.45, 1.90, [(0, "shock"), (2, "flat"), (6, "shock2"), (10, "flat"), (14, "question"), (18, "shock"), (22, "flat"), (26, "flat"), (30, "shock2"), (34, "flat"), (38, "question"), (42, "shock"), (46, "flat"), (50, "flat"), (54, "shock2"), (58, "flat"), (62, "question"), (66, "shock"), (70, "flat"), (74, "flat"), (78, "shock2"), (82, "flat"), (86, "question"), (90, "shock"), (94, "flat"), (98, "flat"), (102, "shock2"), (106, "flat")]),
     ])

# ---- S3 market clearing shelves: 9.50-11.86 s, global 286..356 (71 f)
shot(id="S3", set="market", f0=286, f1=356,
     cam=dict(loc=(0.0, -2.6, 1.62), tgt=(0.0, 2.3, 0.86), lens=33.5, push=0.0003,
              keys=[(-8, (0.0, -2.6, 1.62), (0.0, 2.3, 0.86), 33.5),
                    (20, (0.25, -2.45, 1.64), (0.25, 2.3, 0.94), 29.9),
                    (23, (0.25, -2.45, 1.64), (0.25, 2.3, 0.94), 29.9),
                    (68, (-0.25, -2.675, 1.6), (-0.25, 2.3, 0.82), 33.5)]),
     actors=[
         A("engineer", 0.15, 2.30, 2.00, [(0, "sweep2"), (6, "sweep1"), (12, "sweep2"), (18, "sweep1"), (24, "sweep2"), (30, "sweep1"), (36, "sweep2"), (42, "sweep1"), (48, "sweep2"), (54, "sweep1"), (62, "proud"), (66, "proud2")]),
     ])

# ---- S4 garage: 11.86-14.18 s, global 357..425 (69 f)
shot(id="S4", set="garage", f0=357, f1=425,
     cam=dict(loc=(0.14, -6.4, 1.45), tgt=(0.14, 0.7, 0.42), lens=33.0, push=0.0003,
              keys=[(-8, (0.14, -6.4, 1.45), (0.14, 0.7, 0.42), 33.0),
                    (20, (0.2, -6.2, 1.5), (0.2, 0.7, 0.95), 29.4),
                    (23, (0.2, -6.2, 1.5), (0.2, 0.7, 0.95), 29.4),
                    (66, (0.08, -6.5, 1.4), (0.08, 0.7, 1.355), 33.0)]),
     actors=[
         A("engineer", -0.45, 0.45, 2.02, [(0, "proud"), (6, "proud2"), (12, "push"), (18, "proud"), (24, "push2"), (30, "proud"), (36, "push"), (42, "proud2"), (48, "cheer"), (54, "cheer2"), (60, "proud"), (66, "cheer")]),
     ])

# ---- S5 checkout question: 14.18-17.42 s, global 426..523 (98 f)
shot(id="S5", set="checkout", f0=426, f1=523,
     cam=dict(loc=(0.02, -4.2, 1.74), tgt=(0.02, 0.85, 1.04), lens=32.5, push=0.0003,
              keys=[(-8, (0.02, -4.2, 1.74), (0.02, 0.85, 1.04), 32.5),
                    (21, (0.07, -4.02, 1.77), (0.07, 0.85, 1.14), 28.9),
                    (24, (0.07, -4.02, 1.77), (0.07, 0.85, 1.14), 28.9),
                    (53, (-0.03, -4.29, 1.71), (-0.03, 0.85, 0.99), 32.5),
                    (56, (-0.03, -4.29, 1.71), (-0.03, 0.85, 0.99), 32.5),
                    (95, (0.07, -4.02, 1.77), (0.07, 0.85, 1.14), 28.9)]),
     actors=[
         A("cashier", 0.55, 0.85, 1.92, [(0, "idle2"), (6, "talk1"), (12, "talk2"), (18, "talk3"), (24, "talk2"), (30, "talk1"), (36, "question"), (42, "talk3"), (48, "question"), (54, "talk2"), (60, "talk1"), (66, "question"), (72, "talk2"), (78, "talk1"), (84, "question"), (90, "talk3"), (95, "question")]),
         A("engineer", -0.55, 0.82, 2.00, [(0, "idle"), (6, "idle2"), (12, "idle3"), (18, "flat"), (24, "flat2"), (30, "idle2"), (36, "flat"), (42, "flat2"), (48, "shrug"), (54, "flat"), (60, "idle2"), (66, "shock"), (72, "shock2"), (78, "flat"), (84, "flat2"), (90, "idle")]),
     ])

# ---- S6 checkout cold reply: 17.42-20.48 s, global 524..614 (91 f)
shot(id="S6", set="checkout", f0=524, f1=614,
     cam=dict(loc=(-0.04, -4.1, 1.74), tgt=(-0.04, 0.85, 1.08), lens=30.5, push=0.0003,
              keys=[(-8, (-0.04, -4.1, 1.74), (-0.04, 0.85, 1.08), 30.5),
                    (23, (0.01, -3.92, 1.77), (0.01, 0.85, 1.18), 26.9),
                    (26, (0.01, -3.92, 1.77), (0.01, 0.85, 1.18), 26.9),
                    (57, (-0.09, -4.19, 1.71), (-0.09, 0.85, 1.03), 30.5),
                    (60, (-0.09, -4.19, 1.71), (-0.09, 0.85, 1.03), 30.5),
                    (88, (0.01, -3.92, 1.77), (0.01, 0.85, 1.18), 26.9)]),
     actors=[
         A("engineer", -0.55, 0.82, 2.00, [(0, "flat"), (5, "flat2"), (10, "flat"), (15, "flat2"), (20, "flat"), (25, "flat2"), (30, "flat"), (35, "flat2"), (40, "flat"), (45, "flat2"), (50, "flat"), (55, "flat2"), (62, "flat"), (66, "shock"), (70, "shock2"), (76, "flat"), (82, "flat2"), (88, "flat")]),
         A("cashier", 0.55, 0.85, 1.92, [(0, "question"), (5, "idle2"), (10, "hold"), (15, "question"), (20, "idle"), (25, "hold"), (30, "question"), (35, "idle2"), (40, "hold_l"), (45, "question"), (50, "hold"), (55, "question"), (60, "shock"), (65, "shock2"), (70, "shock"), (75, "shock2"), (80, "shock"), (86, "shock2")]),
     ])

# ---- S7 office staff laugh + name: 20.48-24.54 s, global 615..736 (122 f)
shot(id="S7", set="office", f0=615, f1=736,
     cam=dict(loc=(-1.55, -5.3, 1.7), tgt=(-1.55, 0.9, 1.12), lens=24.0, push=0.0003,
              keys=[(-8, (-1.55, -5.3, 1.7), (-1.55, 0.9, 1.12), 24.0),
                    (33, (-1.27, -5.08, 1.74), (-1.27, 0.9, 1.22), 20.4),
                    (36, (-1.27, -5.08, 1.74), (-1.27, 0.9, 1.22), 20.4),
                    (77, (-1.83, -5.41, 1.66), (-1.83, 0.9, 1.07), 24.0),
                    (80, (-1.83, -5.41, 1.66), (-1.83, 0.9, 1.07), 24.0),
                    (119, (-1.27, -5.08, 1.74), (-1.27, 0.9, 1.22), 20.4)]),
     actors=[
         A("staff1", -2.88, 0.92, 1.86, [(0, "laugh1"), (4, "laugh2"), (8, "laugh3"), (12, "laugh1"), (16, "laugh2"), (20, "laugh3"), (24, "laugh1"), (28, "laugh2"), (32, "laugh3"), (36, "laugh1"), (40, "laugh2"), (44, "laugh3"), (48, "laugh1"), (52, "laugh2"), (56, "laugh3"), (60, "laugh1"), (64, "laugh2"), (68, "laugh3"), (72, "laugh1"), (76, "idle"), (82, "talk1"), (88, "shock"), (94, "shock2"), (100, "shock"), (106, "shock2"), (112, "shock"), (118, "shock2")]),
         A("staff2", -2.08, 0.95, 1.80, [(0, "laugh2"), (4, "laugh3"), (8, "laugh1"), (12, "laugh2"), (16, "laugh3"), (20, "laugh1"), (24, "laugh2"), (28, "laugh3"), (32, "laugh1"), (36, "laugh2"), (40, "laugh3"), (44, "laugh1"), (48, "laugh2"), (52, "laugh3"), (56, "laugh1"), (60, "laugh2"), (64, "laugh3"), (68, "laugh1"), (72, "laugh2"), (76, "idle"), (82, "talk2"), (88, "shock"), (94, "shock2"), (100, "shock"), (106, "shock2"), (112, "shock"), (118, "shock2")]),
         A("staff3", -1.28, 0.92, 1.94, [(0, "laugh3"), (4, "laugh1"), (8, "laugh2"), (12, "laugh3"), (16, "laugh1"), (20, "laugh2"), (24, "laugh3"), (28, "laugh1"), (32, "laugh2"), (36, "laugh3"), (40, "laugh1"), (44, "laugh2"), (48, "laugh3"), (52, "laugh1"), (56, "laugh2"), (60, "laugh3"), (64, "laugh1"), (68, "laugh2"), (72, "laugh3"), (76, "idle"), (82, "talk1"), (88, "shock"), (94, "shock2"), (100, "shock"), (106, "shock2"), (112, "shock"), (118, "shock2")]),
         A("engineer", -0.50, 0.55, 2.00, [(0, "flat"), (5, "flat2"), (10, "flat"), (15, "flat2"), (20, "flat"), (25, "flat2"), (30, "proud"), (35, "proud2"), (40, "proud"), (45, "flat"), (50, "flat2"), (55, "flat"), (60, "flat2"), (65, "flat"), (70, "proud"), (75, "proud2"), (80, "flat"), (85, "flat2"), (90, "proud"), (95, "proud2"), (100, "cheer"), (106, "proud"), (112, "cheer2"), (118, "proud2")]),
     ])

# ---- S8 office "why pay $3,100": 24.54-28.50 s, global 737..855 (119 f)
shot(id="S8", set="office", f0=737, f1=855,
     cam=dict(loc=(0.0, -4.45, 1.68), tgt=(0.0, 0.85, 1.0), lens=32.5, push=0.0003,
              keys=[(-8, (0.0, -4.45, 1.68), (0.0, 0.85, 1.0), 32.5),
                    (21, (0.08, -4.25, 1.71), (0.08, 0.85, 1.1), 28.9),
                    (24, (0.08, -4.25, 1.71), (0.08, 0.85, 1.1), 28.9),
                    (53, (-0.08, -4.55, 1.65), (-0.08, 0.85, 0.95), 32.5),
                    (56, (-0.08, -4.55, 1.65), (-0.08, 0.85, 0.95), 32.5),
                    (85, (0.08, -4.25, 1.71), (0.08, 0.85, 1.1), 28.9),
                    (88, (0.08, -4.25, 1.71), (0.08, 0.85, 1.1), 28.9),
                    (116, (-0.08, -4.55, 1.65), (-0.08, 0.85, 0.95), 32.5)]),
     actors=[
         A("engineer", -0.55, 0.75, 2.02, [(0, "hold_receipt"), (5, "hold_receipt2"), (10, "hold_receipt"), (15, "hold_receipt2"), (20, "hold_receipt"), (25, "hold_receipt2"), (30, "hold_receipt"), (35, "hold_receipt2"), (40, "hold_receipt"), (45, "hold_receipt2"), (50, "hold_receipt"), (55, "hold_receipt2"), (60, "hold_receipt"), (66, "shrug"), (72, "hold_receipt"), (78, "hold_receipt2"), (84, "wait"), (90, "hold_receipt"), (96, "shrug"), (102, "hold_receipt"), (108, "hold_receipt2"), (114, "hold_receipt")]),
         A("staff2", 0.55, 0.95, 1.84, [(0, "idle"), (5, "idle2"), (10, "idle3"), (15, "idle"), (20, "shock"), (25, "shock2"), (30, "talk1"), (35, "talk2"), (40, "talk1"), (45, "talk2"), (50, "shrug"), (55, "idle"), (60, "idle2"), (65, "point_r"), (70, "shrug"), (75, "idle"), (80, "shock"), (85, "shock2"), (90, "idle"), (95, "shrug"), (100, "idle2"), (105, "shock"), (110, "shrug"), (115, "idle")]),
     ])

# ---- S9 office whiteboard offer: 28.50-34.00 s, global 856..1021 (166 f)
shot(id="S9", set="office", f0=856, f1=1021,
     cam=dict(loc=(2.05, -4.7, 1.62), tgt=(2.05, 2.4, 1.04), lens=33.5, push=0.0003,
              keys=[(-8, (2.05, -4.7, 1.62), (2.05, 2.4, 1.04), 33.5),
                    (20, (2.14, -4.35, 1.65), (2.14, 2.4, 1.16), 29.9),
                    (23, (2.14, -4.35, 1.65), (2.14, 2.4, 1.16), 29.9),
                    (51, (1.96, -4.875, 1.59), (1.96, 2.4, 0.98), 33.5),
                    (54, (1.96, -4.875, 1.59), (1.96, 2.4, 0.98), 33.5),
                    (82, (2.14, -4.35, 1.65), (2.14, 2.4, 1.16), 29.9),
                    (85, (2.14, -4.35, 1.65), (2.14, 2.4, 1.16), 29.9),
                    (113, (1.96, -4.875, 1.59), (1.96, 2.4, 0.98), 33.5),
                    (116, (1.96, -4.875, 1.59), (1.96, 2.4, 0.98), 33.5),
                    (163, (2.14, -4.35, 1.65), (2.14, 2.4, 1.16), 29.9)]),
     actors=[
         A("engineer", 1.32, 2.30, 2.00, [(0, "point_r"), (6, "hold_barcode"), (12, "point_r2"), (18, "hold_barcode"), (24, "point_r"), (30, "proud"), (36, "hold_barcode"), (42, "point_r2"), (48, "proud2"), (54, "cheer"), (60, "hold_barcode"), (66, "proud"), (72, "point_r"), (78, "cheer2"), (84, "proud2"), (90, "hold_barcode"), (96, "cheer"), (102, "proud"), (108, "cheer2"), (114, "point_r"), (120, "proud"), (126, "cheer2"), (132, "point_r2"), (138, "proud2"), (144, "cheer"), (150, "proud2"), (156, "cheer2"), (162, "proud"), (168, "point_r"), (174, "hold_barcode"), (180, "point_r2"), (186, "hold_barcode"), (192, "point_r"), (198, "proud")]),
         A("staff1", 2.88, 2.35, 1.88, [(0, "idle"), (6, "idle2"), (12, "point_l"), (18, "idle"), (24, "talk1"), (30, "point_l"), (36, "proud"), (42, "talk2"), (48, "point_l"), (54, "idle2"), (60, "proud2"), (66, "cheer"), (72, "idle"), (78, "point_l"), (84, "talk1"), (90, "cheer2"), (96, "proud"), (102, "wait"), (108, "cheer"), (114, "wait"), (120, "proud2"), (126, "cheer2"), (132, "wait"), (138, "proud"), (144, "cheer"), (150, "wait"), (156, "cheer2"), (162, "proud"), (168, "idle"), (174, "idle2"), (180, "point_l"), (186, "idle"), (192, "talk1"), (198, "point_l")]),
     ])

# ---- S10a checkout counting: 34.00-38.76 s, global 1022..1163 (142 f)
shot(id="S10a", set="checkout", f0=1022, f1=1163,
     cam=dict(loc=(0.02, -4.1, 1.74), tgt=(0.02, 0.85, 1.02), lens=31.5, push=0.0003,
              keys=[(-8, (0.02, -4.1, 1.74), (0.02, 0.85, 1.02), 31.5),
                    (18, (0.06, -3.9, 1.77), (0.06, 0.85, 1.12), 28.3),
                    (21, (0.06, -3.9, 1.77), (0.06, 0.85, 1.12), 28.3),
                    (47, (-0.02, -4.2, 1.71), (-0.02, 0.85, 0.97), 31.5),
                    (50, (-0.02, -4.2, 1.71), (-0.02, 0.85, 0.97), 31.5),
                    (76, (0.06, -3.9, 1.77), (0.06, 0.85, 1.12), 28.3),
                    (79, (0.06, -3.9, 1.77), (0.06, 0.85, 1.12), 28.3),
                    (105, (-0.02, -4.2, 1.71), (-0.02, 0.85, 0.97), 31.5),
                    (108, (-0.02, -4.2, 1.71), (-0.02, 0.85, 0.97), 31.5),
                    (139, (0.06, -3.9, 1.77), (0.06, 0.85, 1.12), 28.3)]),
     actors=[
         A("engineer", -0.55, 0.82, 2.00, [(0, "count"), (4, "count2"), (8, "count"), (12, "count2"), (16, "count"), (20, "count2"), (24, "count"), (28, "count2"), (32, "count"), (36, "count2"), (40, "count"), (44, "count2"), (48, "count"), (52, "count2"), (56, "count"), (60, "count2"), (64, "count"), (68, "count2"), (72, "count"), (76, "count2"), (80, "count"), (84, "count2"), (88, "count"), (92, "count2"), (96, "count"), (102, "proud"), (108, "hold_l"), (114, "proud"), (122, "cheer"), (130, "proud"), (136, "cheer2")]),
         A("cashier", 0.58, 0.85, 1.92, [(0, "idle2"), (5, "idle"), (10, "count"), (15, "count2"), (20, "count"), (25, "count2"), (30, "count"), (35, "count2"), (40, "count"), (45, "count2"), (50, "count"), (55, "question"), (60, "count2"), (65, "count"), (70, "question"), (75, "hold"), (80, "count2"), (85, "count"), (90, "question"), (95, "hold"), (100, "question"), (105, "shock"), (110, "shock2"), (115, "shock"), (120, "question"), (125, "hold"), (130, "question"), (136, "shock2")]),
     ])

# ---- S10b checkout ticket tower: 38.76-41.42 s, global 1164..1243 (80 f)
shot(id="S10b", set="checkout", f0=1164, f1=1243,
     cam=dict(loc=(0.06, -4.3, 1.7), tgt=(0.06, 0.85, 1.1), lens=32.5, push=0.0003,
              keys=[(-8, (0.06, -4.3, 1.7), (0.06, 0.85, 1.1), 32.5),
                    (17, (0.1, -4.12, 1.74), (0.1, 0.85, 1.2467), 29.3),
                    (20, (0.1, -4.12, 1.74), (0.1, 0.85, 1.2467), 29.3),
                    (45, (0.02, -4.39, 1.66), (0.02, 0.85, 1.2433), 32.5),
                    (48, (0.02, -4.39, 1.66), (0.02, 0.85, 1.2433), 32.5),
                    (77, (0.1, -4.12, 1.74), (0.1, 0.85, 1.42), 29.3)]),
     actors=[
         A("engineer", -0.50, 0.82, 2.00, [(0, "hold"), (5, "proud"), (10, "hold_l"), (15, "proud2"), (20, "hold"), (25, "proud"), (30, "cheer"), (35, "proud2"), (40, "cheer2"), (45, "hold_l"), (50, "proud"), (55, "cheer"), (60, "proud2"), (65, "cheer2"), (70, "proud"), (75, "cheer")]),
         A("cashier", 0.64, 0.85, 1.92, [(0, "shock"), (5, "shock2"), (10, "hold"), (15, "shock"), (20, "question"), (25, "shock2"), (30, "shock"), (35, "shrug"), (40, "shock2"), (45, "shock"), (50, "question"), (55, "shock2"), (60, "shock"), (65, "shrug"), (70, "shock2"), (75, "shock")]),
     ])

# ---- S11 office problem: 41.42-44.92 s, global 1244..1348 (105 f)
shot(id="S11", set="office", f0=1244, f1=1348,
     cam=dict(loc=(-2.05, -4.2, 1.7), tgt=(-2.05, 0.95, 0.98), lens=29.0, push=0.0003,
              keys=[(-8, (-2.05, -4.2, 1.7), (-2.05, 0.95, 0.98), 29.0),
                    (25, (-1.97, -3.98, 1.73), (-1.97, 0.95, 1.08), 25.4),
                    (28, (-1.97, -3.98, 1.73), (-1.97, 0.95, 1.08), 25.4),
                    (61, (-2.13, -4.31, 1.67), (-2.13, 0.95, 0.93), 29.0),
                    (64, (-2.13, -4.31, 1.67), (-2.13, 0.95, 0.93), 29.0),
                    (102, (-1.97, -3.98, 1.73), (-1.97, 0.95, 1.08), 25.4)]),
     actors=[
         A("engineer", -2.46, 0.95, 1.95, [(0, "flat"), (4, "count"), (8, "cut1"), (12, "cut2"), (16, "cut1"), (20, "cut2"), (24, "cut1"), (28, "cut2"), (32, "cut1"), (36, "cut2"), (40, "panic1"), (46, "cut1"), (52, "panic1"), (58, "cut2"), (64, "flat2"), (70, "panic1"), (76, "cut1"), (82, "panic1"), (88, "flat2"), (94, "panic1"), (100, "shock")]),
         A("staff2", -1.38, 0.95, 1.84, [(0, "idle"), (5, "idle2"), (10, "shock"), (15, "idle"), (20, "shock2"), (25, "idle2"), (30, "talk1"), (35, "shock"), (40, "talk2"), (45, "idle"), (50, "shock2"), (55, "idle2"), (60, "talk1"), (65, "shock"), (70, "talk2"), (75, "shock2"), (80, "talk1"), (85, "shock"), (90, "talk2"), (95, "shock2"), (100, "shock")]),
     ])

# ---- S12 charity: 44.92-50.00 s, global 1349..1500 (152 f)
shot(id="S12", set="charity", f0=1349, f1=1500,
     cam=dict(loc=(0.2, -5.3, 1.86), tgt=(0.2, 1.0, 1.03), lens=30.0, push=0.0003,
              keys=[(-8, (0.2, -5.3, 1.86), (0.2, 1.0, 1.03), 30.0),
                    (20, (0.26, -5.08, 1.89), (0.26, 1.0, 1.13), 26.8),
                    (23, (0.26, -5.08, 1.89), (0.26, 1.0, 1.13), 26.8),
                    (51, (0.14, -5.41, 1.83), (0.14, 1.0, 0.98), 30.0),
                    (54, (0.14, -5.41, 1.83), (0.14, 1.0, 0.98), 30.0),
                    (82, (0.26, -5.08, 1.89), (0.26, 1.0, 1.13), 26.8),
                    (85, (0.26, -5.08, 1.89), (0.26, 1.0, 1.13), 26.8),
                    (113, (0.14, -5.41, 1.83), (0.14, 1.0, 0.98), 30.0),
                    (116, (0.14, -5.41, 1.83), (0.14, 1.0, 0.98), 30.0),
                    (149, (0.26, -5.08, 1.89), (0.26, 1.0, 1.13), 26.8)]),
     actors=[
         A("engineer", -0.55, 1.05, 1.95, [(0, "proud"), (6, "handover"), (12, "proud2"), (18, "handover"), (24, "proud"), (30, "handover"), (36, "proud2"), (42, "cheer"), (48, "handover"), (54, "proud"), (60, "cheer2"), (66, "handover"), (72, "proud2"), (78, "cheer"), (84, "handover"), (90, "proud"), (96, "cheer2"), (102, "proud2"), (108, "cheer"), (114, "handover"), (120, "cheer2"), (126, "proud"), (132, "cheer"), (138, "handover"), (144, "proud")]),
         A("charity1", 0.25, 1.05, 1.86, [(0, "idle"), (5, "idle2"), (10, "handover"), (16, "proud"), (22, "cut1"), (27, "cut2"), (32, "cut1"), (37, "cut2"), (42, "cut1"), (47, "cut2"), (52, "cut1"), (57, "cut2"), (62, "cut1"), (67, "cut2"), (72, "cut1"), (77, "cut2"), (82, "cheer"), (88, "proud"), (94, "cheer2"), (100, "cut1"), (105, "cut2"), (110, "cheer"), (116, "cheer2"), (122, "proud"), (128, "proud2"), (134, "cheer"), (140, "proud"), (146, "laugh1")]),
         A("charity2", 1.05, 1.05, 1.90, [(0, "idle2"), (5, "idle"), (10, "handover"), (16, "proud2"), (22, "cut1"), (27, "cut2"), (32, "cut1"), (37, "cut2"), (42, "cut1"), (47, "cut2"), (52, "cut1"), (57, "cut2"), (62, "cut1"), (67, "cut2"), (72, "cut1"), (77, "cut2"), (82, "cut1"), (87, "cheer"), (93, "proud"), (99, "cut2"), (104, "cut1"), (109, "cut2"), (114, "cheer"), (120, "cheer2"), (126, "proud"), (132, "proud2"), (138, "cheer"), (144, "cheer2"), (150, "cheer")]),
     ])

# ---- S13 market payoff + loop: 50.00-54.29 s, global 1501..1629 (129 f)
shot(id="S13", set="market", f0=1501, f1=1629,
     cam=dict(loc=(0.28, -6.75, 1.64), tgt=(0.28, 0.6, 0.64), lens=34.0, push=0.0002,
              keys=[(-8, (0.28, -6.75, 1.64), (0.28, 0.6, 0.64), 34.0),
                    (20, (0.28, -6.75, 1.62), (0.28, 0.6, 0.86), 39.2),
                    (26, (0.28, -6.75, 1.62), (0.28, 0.6, 0.86), 39.2),
                    (50, (0.42, -6.65, 1.64), (0.42, 0.6, 0.8), 37.6),
                    (56, (0.42, -6.65, 1.64), (0.42, 0.6, 0.8), 37.6),
                    (80, (0.48, -6.45, 1.66), (0.48, 0.6, 0.74), 34.8),
                    (86, (0.48, -6.45, 1.66), (0.48, 0.6, 0.74), 34.8),
                    (128, (0.3402, -7.5185, 1.6736), (0.3402, 0.6, 0.5406), 42.535)]),
     actors=[
         A("engineer", -0.28, 0.20, 2.02, [(0, "hold_ticket"), (5, "hold_ticket2"), (10, "hold_ticket"), (15, "hold_ticket2"), (20, "cheer"), (26, "hold_ticket"), (32, "hold_ticket2"), (38, "cheer2"), (44, "hold_ticket"), (50, "proud"), (56, "hold"), (62, "hold_l"), (68, "proud"), (74, "proud2"), (80, "cheer"), (86, "hold_ticket"), (92, "toss1"), (96, "toss2"), (100, "toss1"), (104, "toss2"), (108, "toss1"), (112, "toss2"), (116, "toss1"), (120, "toss2"), (124, "toss1"), (128, "toss1")]),
         A("cashier", 0.98, -0.35, 1.90, [(0, "laugh1"), (4, "cheer"), (8, "cheer2"), (12, "laugh1"), (16, "cheer"), (20, "cheer2"), (24, "laugh1"), (28, "cheer"), (32, "cheer2"), (36, "laugh1"), (40, "cheer"), (44, "cheer2"), (48, "laugh1"), (52, "proud"), (56, "proud2"), (60, "laugh1"), (64, "proud"), (68, "proud2"), (72, "laugh1"), (76, "proud"), (80, "proud2"), (84, "laugh1"), (88, "flat"), (92, "flat2"), (96, "flat"), (100, "flat2"), (104, "flat"), (108, "flat2"), (112, "flat"), (116, "flat2"), (120, "flat"), (124, "flat2"), (128, "flat")]),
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
    if spec.get("bob"):
        dx_a, dz_a, per, ph = spec["bob"]
        for ob in planes.values():
            bx, by, bz = ob["bx"], ob["by"], ob["bz"]
            for f in range(n):
                ang = 2.0 * math.pi * (f + ph) / per
                ob.location = (bx + dx_a * math.sin(ang), by, bz + dz_a * (0.5 - 0.5 * math.cos(ang)))
                ob.keyframe_insert("location", frame=f)
            for fc in fcurves_of(ob):
                if fc.data_path == "location":
                    for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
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


def _s1_common(sc, name):
    C_P = sc["_pgC"]["objetos"]
    shift_cart(sc, 0.44, 0.44)
    heap_layers(name, 0.50, 0.74, 0.56, 1.80, c=C_P, seed=5, spacing=0.20, cup_r=0.10, cup_h=0.14, layer_h=0.128, density=0.88)

def _s1_cups(sc, C_P, mt, n, seed, fly_from, fg_list, bounce_list):
    rnd = random.Random(seed); cups, lids = cup_mats(); band = mat_paint("s1band", "#F2E2C0", rough=0.6, noise=0.05, scale=22)
    for i, fs in enumerate(range(fly_from, n - 1, 8)):
        g = free_cup(sc, C_P, "flycup%d_%d" % (seed, i), cups[i % len(cups)], lids[i % len(lids)], band, r=0.10, h=0.15)
        a = (0.18, 0.12, 1.72)
        b = (0.50 + rnd.uniform(-0.30, 0.30), 0.72 + rnd.uniform(-0.10, 0.06), 1.78 + rnd.uniform(-0.10, 0.03))
        f1 = fs + 11
        keys = [(fs, a[0], a[1], a[2], 1.0)] + arc_keys(a, b, fs, f1, up=0.55, scale=1.0, fade=2)[1:]
        g.key(keys, hide=(max(0, fs), f1 + 3))
    for i, fs in enumerate(fg_list):
        g = free_cup(sc, C_P, "fgcup%d_%d" % (seed, i), cups[(i + 1) % len(cups)], lids[i % len(lids)], band, r=0.11, h=0.16)
        a = (-1.9, -1.5, 0.50); b = (1.9, -1.6, 0.80); f1 = fs + 16
        keys = [(fs, a[0], a[1], a[2], 1.5)]
        for f in range(fs + 1, f1 + 1):
            u = (f - fs) / float(f1 - fs)
            keys.append((f, a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u + 0.95 * 4 * u * (1 - u), 1.5))
        keys += [(f1 + 2, b[0] + 0.1, b[1], b[2] + 0.05, 1.4), (f1 + 4, b[0] + 0.2, b[1], b[2] - 0.05, 0.001)]
        g.key(keys, hide=(max(0, fs), f1 + 5))
    for i, fs in enumerate(bounce_list):
        g = free_cup(sc, C_P, "bouncecup%d_%d" % (seed, i), cups[(i + 2) % len(cups)], lids[i % len(lids)], band, r=0.095, h=0.14)
        a = (0.14, 0.1, 1.74); b = (0.94 + 0.12 * i, -0.30, 0.02); f1 = fs + 10
        keys = [(fs, a[0], a[1], a[2], 1.0)]
        for f in range(fs + 1, f1 + 1):
            u = (f - fs) / float(f1 - fs)
            keys.append((f, a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + 0.45 * 4 * u * (1 - u) + (b[2] - a[2]) * u * u, 1.0))
        bp = keys[-1]
        keys += [(f1 + 4, bp[1] + 0.22, bp[2] - 0.1, 0.26, 1.0), (f1 + 9, bp[1] + 0.42, bp[2] - 0.2, 0.02, 1.0), (f1 + 12, bp[1] + 0.5, bp[2] - 0.25, 0.0, 0.001)]
        g.key(keys, hide=(max(0, fs), f1 + 13))

def extra_S1a(sc, sh, n, C, mt):
    """tight hook: full heap + tossing cups"""
    _s1_common(sc, "heapS1a")
    _s1_cups(sc, C["objetos"], mt, n, 3, fly_from=2, fg_list=(2, 10, 18, 26, 34), bounce_list=(14, 30))

def extra_S1b(sc, sh, n, C, mt):
    """wide hook: full heap + cup rain + tumbling foreground cups + bouncing cups"""
    _s1_common(sc, "heapS1b")
    _s1_cups(sc, C["objetos"], mt, n, 4, fly_from=2, fg_list=(2, 14, 26, 38, 50, 62, 74, 86, 98), bounce_list=(6, 34, 58, 80, 98))

def extra_S2(sc, sh, n, C, mt):
    C_FX = C["fx"]; shift_cart(sc, 0.54, 1.43)
    s10 = sign("s2_10", "10 BRANCHES", (0.56, 0.95, 2.02), 0.22, mt, C_FX, bg="teal", txt="gold")
    pop(s10, 98, dur=8)
    sOPEN = sign("s2_open", "OPEN", (-0.58, 0.95, 2.06), 0.22, mt, C_FX, bg="green", txt="cream")
    pop(sOPEN, 128, dur=8)
    C_P = C["objetos"]; cups, lids = cup_mats(); band = mat_paint("s2band", "#F2E2C0", rough=0.6, noise=0.05, scale=22)
    for i, fs in enumerate((14, 66, 114)):
        g = free_cup(sc, C_P, "s2fg%d" % i, cups[i % len(cups)], lids[i % len(lids)], band, r=0.11, h=0.16)
        a = (-1.8, -1.4, 0.5); b = (1.8, -1.5, 0.8); f1 = fs + 14
        g.key(arc_keys(a, b, fs, f1, up=0.85, scale=1.4, fade=3), hide=(max(0, fs), f1 + 4))
    for i, fs in enumerate((40, 88)):
        g = free_cup(sc, C_P, "s2hop%d" % i, cups[(i + 2) % len(cups)], lids[i % len(lids)], band, r=0.09, h=0.14)
        a = (1.50, 0.45, 1.10); b = (1.72, 0.10, 0.03); f1 = fs + 9
        g.key(arc_keys(a, b, fs, f1, up=0.35, scale=1.0, fade=2), hide=(max(0, fs), f1 + 3))


def extra_S3(sc, sh, n, C, mt):
    C_P = C["objetos"]; sc_ = sc
    # clear shelf rows at sweep frames (row index -> frame)
    clear_back = {4: 12, 3: 20, 2: 30, 1: 42, 0: 52}
    clear_side = {4: 20, 3: 30, 2: 42, 1: 52, 0: 58}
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
    cups, lids = cup_mats(); band = mat_paint("s3band", "#F2E2C0", rough=0.6, noise=0.05, scale=22)
    rnd = random.Random(9); k = 0
    waves = ((8, [(-1.0, 4.15, 2.55), (-0.4, 4.15, 2.55), (0.7, 4.15, 2.55), (-0.7, 4.15, 2.0), (0.5, 4.15, 2.0), (0.1, 4.15, 2.9)]),
             (24, [(-0.9, 4.15, 1.55), (-0.2, 4.15, 1.55), (0.8, 4.15, 1.55), (0.3, 4.15, 2.55), (-0.5, 4.15, 2.6), (-0.1, 4.15, 1.1)]),
             (40, [(-0.6, 4.15, 3.0), (0.4, 4.15, 3.0), (-0.1, 4.15, 2.1), (0.9, 4.15, 2.1), (0.2, 4.15, 1.55), (-0.8, 4.15, 2.1)]),
             (52, [(-0.5, 4.15, 1.3), (0.6, 4.15, 1.3), (0.0, 4.15, 2.0), (0.7, 4.15, 2.6), (-0.3, 4.15, 2.7), (0.3, 4.15, 1.7)]))
    for (fr, starts) in waves:
        for (sx, sy, sz) in starts:
            g = free_cup(sc, C_P, "s3fly%d" % k, cups[k % len(cups)], lids[k % len(lids)], band, r=0.10, h=0.15)
            a = (sx, sy, sz); f0 = fr + rnd.randrange(0, 4); f1 = f0 + 13
            b = (2.4 + rnd.uniform(-0.2, 0.4), 1.2 + rnd.uniform(-0.4, 0.5), 0.35 + rnd.uniform(0, 0.3))
            g.key(arc_keys(a, b, f0, f1, up=0.8, scale=1.15, fade=2), hide=(f0, f1 + 3)); k += 1


def extra_S4(sc, sh, n, C, mt):
    C_P = C["objetos"]; cups, lids = cup_mats(); band = mat_paint("s4band", "#F2E2C0", rough=0.6, noise=0.05, scale=22)
    rnd = random.Random(41)
    for i, fs in enumerate((6, 12, 20, 28, 36, 44, 52, 58)):
        g = free_cup(sc, C_P, "s4fall%d" % i, cups[i % len(cups)], lids[i % len(lids)], band, r=0.10, h=0.15)
        a = (0.35 + rnd.uniform(-0.1, 0.5), 0.25, 1.35 + rnd.uniform(-0.1, 0.2)); b = (0.95 + rnd.uniform(-0.15, 0.3), -0.45, 0.05); f1 = fs + 11
        keys = [(fs, a[0], a[1], a[2], 1.0)]
        for f in range(fs + 1, f1 + 1):
            u = (f - fs) / float(f1 - fs)
            keys.append((f, a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u + 0.5 * 4 * u * (1 - u), 1.0))
        keys += [(f1 + 3, b[0] + 0.25, b[1] - 0.1, 0.18, 1.0), (f1 + 6, b[0] + 0.4, b[1] - 0.2, 0.02, 1.0), (f1 + 9, b[0] + 0.48, b[1] - 0.25, 0.0, 0.001)]
        g.key(keys, hide=(fs, f1 + 10))

def extra_S6(sc, sh, n, C, mt):
    # Y2K badge standing on the counter between them, pops on "2000" (local 59)
    x, y, z = -0.06, 1.10, 2.42
    objs = sign("s6_y2k", "Y2K!", (x, y, z), 0.24, mt, C["fx"], bg="gold", txt="plate", pad_x=0.08, pad_z=0.06)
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
        pop(cg, 34 + i * 2, dur=6, over=1.25)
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
        f = 14 + i * 6
        g.key([(0, cx, -0.09, 1.015, 0.001), (f, cx, -0.09, 1.015, 0.001), (f + 2, cx, -0.09, 1.045, 1.25), (f + 5, cx, -0.09, 1.015, 1.0)], hide=(f, None), interp="LINEAR")
    t1 = sign("s10_mult", "10 x $0.25", (-0.02, 0.55, 2.58), 0.30, mt, C["fx"], bg="plate", txt="cream")
    pop(t1, 38, dur=8)
    t2 = sign("s10_res", "= $2.50", (-0.02, 0.50, 2.20), 0.34, mt, C["fx"], bg="green", txt="gold")
    pop(t2, 100, dur=8)


def extra_S10b(sc, sh, n, C, mt):
    C_FX = C["fx"]
    rnd = random.Random(21)
    # ticket tower on the counter: 29 golden tickets rising taller than the cashier
    for i in range(29):
        z = 1.06 + i * 0.048
        f = 4 + i * 2
        dx = rnd.uniform(-0.035, 0.035); rz = rnd.uniform(-0.10, 0.10)
        objs = [box("s10b_tk%d" % i, (0.04 + dx, 0.02 + rnd.uniform(-0.01, 0.01), z), (0.46, 0.30, 0.05), mt["gold"], rot=(0, 0, rz), bevel=0.02, c=C_FX),
                box("s10b_tk%d_l" % i, (0.04 + dx - 0.10, 0.02 - 0.15, z), (0.2, 0.012, 0.028), mt["plate"], rot=(0, 0, rz), c=C_FX)]
        pop(objs, f, dur=5, over=1.10)
        # drop-in: each ticket lands from above onto the tower top
        for o in objs:
            ox, oy, oz = o.location
            o.location = (ox, oy, oz + 0.55); o.keyframe_insert("location", frame=f - 1)
            o.location = (ox, oy, oz + 0.22); o.keyframe_insert("location", frame=f)
            o.location = (ox, oy, oz + 0.04); o.keyframe_insert("location", frame=f + 2)
            o.location = (ox, oy, oz); o.keyframe_insert("location", frame=f + 4)
            for fc in fcurves_of(o):
                if fc.data_path == "location":
                    for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    tk = sign("s10b_top", "1,000 MILES", (0.04, 0.0, 2.92), 0.14, mt, C_FX, bg="gold", txt="plate", pad_x=0.06, pad_z=0.04)
    pop(tk, 62, dur=8)


def extra_S11(sc, sh, n, C, mt):
    C_P = C["objetos"]; C_FX = C["fx"]
    # carton piles on the desk (desk top z=0.91)
    boxmats = [mat_paint("s11_box%d" % i, col, rough=0.66, noise=0.09, scale=5) for i, col in enumerate(["#C98A3E", "#B87532", "#D9A154", "#A8673C"])]
    lab = mat_paint("s11_lab", "#F6ECD4", rough=0.65, noise=0.04, scale=5)
    def carton(name, x, y, z, rz):
        box(name, (x, y, z), (0.50, 0.36, 0.36), boxmats[abs(hash(name)) % 4], rot=(0, 0, rz), bevel=0.025, c=C_P)
        box(name + "_lab", (x, y - 0.185, z), (0.28, 0.012, 0.18), lab, rot=(0, 0, rz), c=C_P)
    for i, (dx, dz, rz) in enumerate(((0, 0.18, 0.06), (0.02, 0.54, -0.08), (-0.03, 0.90, 0.10))):
        carton("s11_lbox%d" % i, -3.00 + dx, 0.30, 0.91 + dz, rz)
    for i, (dx, dz, rz) in enumerate(((0, 0.18, -0.05), (0.03, 0.54, 0.08), (-0.02, 0.90, -0.03))):
        carton("s11_rbox%d" % i, -1.86 + dx, 0.30, 0.91 + dz, rz)
    # calendar on the wall
    cx, cy, cz = -1.20, 3.08, 2.52
    box("s11_cal_bg", (cx, cy, cz), (0.58, 0.06, 0.70), mt["plate"], bevel=0.02, c=C_FX)
    box("s11_cal_head", (cx, cy - 0.04, cz + 0.28), (0.58, 0.03, 0.14), mt["red"], c=C_FX)
    box("s11_cal_face", (cx, cy - 0.035, cz - 0.06), (0.50, 0.03, 0.50), mt["white"], c=C_FX)
    tx = text("s11_cal_tx", "MAY", (cx, cy - 0.06, cz + 0.06), 0.20, mt["red"], rot=(math.pi / 2, 0, 0), extrude=0.01, c=C_FX)
    # flipping pages hinged at their top edge
    for i, f0 in enumerate((14, 42, 70, 94)):
        pg = box("s11_page%d" % i, (cx, cy - 0.08, cz - 0.06), (0.50, 0.012, 0.50), mt["paper"], c=C_FX)
        pg.data.transform(__import__("mathutils").Matrix.Translation((0, 0, -0.25)))
        pg.location.z = cz - 0.06 + 0.25
        for fr, ang in ((f0, 0.0), (f0 + 4, 0.7), (f0 + 8, -2.5)):
            pg.rotation_euler = (ang, 0, 0); pg.keyframe_insert("rotation_euler", frame=fr)
        pg.hide_render = True; pg.keyframe_insert("hide_render", frame=max(0, f0 - 1))
        pg.hide_render = False; pg.keyframe_insert("hide_render", frame=f0)
        pg.hide_render = True; pg.keyframe_insert("hide_render", frame=f0 + 9)
        const_interp(pg, "hide_")
    # barcode strips he cuts: two strips fluttering down
    for k, (bx, by, bz, f_start, f_end) in enumerate(((-2.56, -0.18, 1.02, 22, 60), (-2.30, -0.10, 1.10, 48, 88))):
        strip = box("s11_strip%d" % k, (bx, by, bz), (0.12, 0.012, 0.20), mt["paper"], c=C_FX)
        keys = [(0, bx, by, bz), (f_start, bx, by, bz)]
        for f in range(f_start + 1, f_end + 1):
            u = (f - f_start) / float(f_end - f_start)
            keys.append((f, bx + 0.22 * math.sin(u * 5.0 + k) * (1 - 0.3 * u) + 0.08 * u, by - 0.14 * u, bz + (0.015 - bz) * (u ** 1.6)))
        for (fr, x, y, z) in keys:
            strip.location = (x, y, z); strip.keyframe_insert("location", frame=fr)
        strip.rotation_euler = (0, 0, 0); strip.keyframe_insert("rotation_euler", frame=f_start)
        strip.rotation_euler = (0.4, 1.6, 0.8); strip.keyframe_insert("rotation_euler", frame=f_end)
        strip.hide_render = True; strip.keyframe_insert("hide_render", frame=max(0, f_start - 1))
        strip.hide_render = False; strip.keyframe_insert("hide_render", frame=f_start)
        strip.hide_render = True; strip.keyframe_insert("hide_render", frame=f_end + 1)
        const_interp(strip, "hide_")


def extra_S12(sc, sh, n, C, mt):
    C_P = C["objetos"]; C_FX = C["fx"]
    for ob in list(sc.objects):
        if ob.name.startswith("ch_tbox"):
            ob.location.x += 0.90
        if ob.name.startswith("ch_paper"):
            ob.location.x += 0.15
    rnd = random.Random(33); k = 0
    for f0 in range(26, 130, 6):
        for rep in range(2):
            x0 = 0.55 + rnd.uniform(-0.25, 0.75); y0 = 0.10 + rnd.uniform(0, 0.1); z0 = 1.28 + rnd.uniform(0, 0.12)
            st = box("s12_strip%d" % k, (x0, y0, z0), (0.12, 0.012, 0.21), mt["paper"], c=C_FX)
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
    rnd = random.Random(77); cups, lids = cup_mats(); band = mat_paint("s13band", "#F2E2C0", rough=0.6, noise=0.05, scale=22)
    for i, fs in enumerate(range(82, 118, 8)):
        g = free_cup(sc, C_P, "s13cup%d" % i, cups[i % len(cups)], lids[i % len(lids)], band, r=0.10, h=0.15)
        a = (0.18, 0.12, 1.72); b = (0.50 + rnd.uniform(-0.30, 0.30), 0.72, 1.78 + rnd.uniform(-0.08, 0.04)); f1 = fs + 11
        keys = [(fs, a[0], a[1], a[2], 1.0)] + arc_keys(a, b, fs, f1, up=0.55, scale=1.0, fade=2)[1:]
        g.key(keys, hide=(fs, f1 + 2))
    for i, fs in enumerate((66, 102)):
        g = free_cup(sc, C_P, "s13fg%d" % i, cups[(i + 1) % len(cups)], lids[i % len(lids)], band, r=0.11, h=0.16)
        a = (-1.9, -1.5, 0.55); b = (1.9, -1.6, 0.75); f1 = fs + 14
        g.key(arc_keys(a, b, fs, f1, up=0.95, scale=1.45, fade=3), hide=(fs, f1 + 4))

EXTRAS = dict(S1a=extra_S1a, S1b=extra_S1b, S2=extra_S2, S3=extra_S3, S4=extra_S4, S6=extra_S6, S7=extra_S7, S8=extra_S8, S9=extra_S9,
              S10a=extra_S10a, S10b=extra_S10b, S11=extra_S11, S12=extra_S12, S13=extra_S13)

def build_shot(sc, sh):
    """Add camera, actors, extras to the currently open scene. Returns n (number of local frames)."""
    n = sh["f1"] - sh["f0"] + 1
    sc.frame_start = 0; sc.frame_end = n - 1
    C = dict(mundo=coll("PG_mundo"), objetos=coll("PG_objetos"), luz=coll("PG_luz"), fx=coll("PG_fx"))
    sc["_pgC"] = C
    add_camera(sc, sh["cam"], n)
    for spec in sh["actors"]:
        build_actor_planes(sc, spec, n, C["objetos"])
    ex = EXTRAS.get(sh["id"])
    if ex: ex(sc, sh, n, C, mat_set())
    return n

if __name__ == "__main__":
    # planning print (no bpy needed only when run from blender -b -P shots.py -- plan)
    pass
