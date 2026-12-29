"""sets.py - builds the five painted 3D sets for Pudding Guy 1999.
blender -b -P sets.py -- --set market|checkout|garage|office|charity
Each set is saved as work/sets/set_<name>.blend with lights and world; no characters, no camera."""
import bpy, sys, os, math, random, json
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pghelp import *

P = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a) if "--" in sys.argv else {}
WHICH = P.get("set", "market")

def sun_setup(sc, c, az=26.0, el=46.0, energy=3.6, color=(1.0, 0.84, 0.64), angle=0.10):
    ld = bpy.data.lights.new("sol", "SUN"); ld.energy = energy; ld.color = color; ld.angle = angle
    ob = bpy.data.objects.new("sol", ld); c.objects.link(ob)
    a = math.radians(az); e = math.radians(el)
    L = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))  # toward the light
    ob.rotation_euler = (-L).to_track_quat("-Z", "Y").to_euler()
    return ob

def world_set(sc, col="#BFD2F2", strength=0.32):
    w = bpy.data.worlds.new("world_" + sc.name); sc.world = w; w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes.get("Background"); bg.inputs[0].default_value = (*H(col), 1); bg.inputs[1].default_value = strength
    return w

def pendant(c, x, y, z_cord_top, z_shade, shade_m, glow_m, light_energy=160, r=0.26, name="lamp"):
    box(name + "_cord", (x, y, (z_cord_top + z_shade) / 2), (0.025, 0.025, z_cord_top - z_shade), mat_paint("cord_dark", "#2A2228", rough=0.6, noise=0), c=c)
    # cone shade (open) + bulb
    cyl(name + "_shade", (x, y, z_shade), 0.08, 0.22, shade_m, r2=r, verts=24, c=c)
    cyl(name + "_shade_in", (x, y, z_shade - 0.015), 0.06, 0.19, glow_m, r2=r * 0.88, verts=24, c=c)
    sphere(name + "_bulb", (x, y, z_shade - 0.12), 0.075, glow_m, c=c)
    return light_point(name + "_pt", (x, y, z_shade - 0.18), light_energy, (1.0, 0.78, 0.5), 0.22, c=c)

def shelf_unit(c, side, x, y0, y1, mats, prod_prefix, levels=(0.3, 0.9, 1.5, 2.1), depth=0.62, prod=True, seed=1, back_panel=True):
    """Supermarket shelving running along Y at a given X. side=-1 left wall unit, +1 right wall unit."""
    wood = mats["wood"]; wdark = mats["wdark"]; backm = mats["shelfback"]
    yc = (y0 + y1) / 2; ln = (y1 - y0)
    if back_panel:
        box(prod_prefix + "_back", (x + side * (depth / 2 + 0.03), yc, 1.45), (0.05, ln, 2.9), backm, c=c)
    for li, z in enumerate(levels):
        box("%s_board%d" % (prod_prefix, li), (x, yc, z - 0.025), (depth, ln + 0.06, 0.05), wood, bevel=0.008, c=c)
        box("%s_lip%d" % (prod_prefix, li), (x - side * (depth / 2 - 0.01), yc, z + 0.02), (0.03, ln, 0.06), wdark, c=c)
        # price tags
        for k in range(5):
            yy = y0 + ln * ((k + 0.5) / 5.0)
            box("%s_tag_%d_%d" % (prod_prefix, li, k), (x - side * (depth / 2 + 0.005), yy, z - 0.005), (0.012, 0.13, 0.08), mats["tag"], c=c)
    for k in range(int(ln / 1.6) + 2):
        yy = y0 + min(ln, k * 1.6)
        box("%s_post%d" % (prod_prefix, k), (x - side * (depth / 2 - 0.03), yy, 1.45), (0.07, 0.09, 2.9), wdark, c=c)
    if not prod: return
    rnd = random.Random(seed)
    boxm = mats["boxes"]; cupm = mats["cups"]; lidm = mats["lids"]; cartm = mats["cartons"]
    # products stand on each board, at x slightly in front of back panel
    for li, z in enumerate(levels):
        yy = y0 + 0.14
        k = 0
        while yy < y1 - 0.12:
            r = rnd.random(); px = x + side * (rnd.random() - 0.5) * 0.12 - side * 0.04
            if r < 0.42:
                hh = 0.2 + rnd.random() * 0.1; ww = 0.14 + rnd.random() * 0.05
                ob = box("%s_%d_%03d" % (prod_prefix, li, k), (px, yy, z + hh / 2), (ww + 0.06, ww, hh), boxm[rnd.randrange(len(boxm))], rot=(0, 0, (rnd.random() - 0.5) * 0.15), bevel=0.012, c=c)
                # label
                box("%s_%d_%03d_lb" % (prod_prefix, li, k), (px - side * (ww / 2 + 0.038), yy, z + hh * 0.55), (0.012, ww * 0.72, hh * 0.36), mats["label"][rnd.randrange(len(mats["label"]))], c=c)
                adv = ww + 0.075
            elif r < 0.82:
                hh = 0.13; rr = 0.082
                cyl("%s_%d_%03d" % (prod_prefix, li, k), (px - side * 0.09, yy, z + hh / 2), rr * 0.82, hh, cupm[rnd.randrange(len(cupm))], r2=rr, verts=14, c=c)
                cyl("%s_%d_%03d_b" % (prod_prefix, li, k), (px - side * 0.09, yy, z + hh * 0.48), rr * 0.94, hh * 0.34, mats["band"], r2=rr * 1.03, verts=14, c=c)
                cyl("%s_%d_%03d_l" % (prod_prefix, li, k), (px - side * 0.09, yy, z + hh * 0.99), rr * 1.05, hh * 0.08, lidm[rnd.randrange(len(lidm))], verts=16, c=c)
                adv = 0.2
            else:
                hh = 0.26 + rnd.random() * 0.08
                box("%s_%d_%03d" % (prod_prefix, li, k), (px, yy, z + hh / 2), (0.34, 0.24, hh), cartm[rnd.randrange(len(cartm))], rot=(0, 0, (rnd.random() - 0.5) * 0.12), bevel=0.015, c=c)
                adv = 0.3
            yy += adv; k += 1

def market_mats():
    M = {}
    M["wood"] = mat_paint("mk_wood", "#C07A48", rough=0.62, noise=0.10, scale=3.5)
    M["wdark"] = mat_paint("mk_wdark", "#6A3A22", rough=0.6, noise=0.08, scale=4)
    M["shelfback"] = mat_paint("mk_back", "#F1D49A", rough=0.78, noise=0.10, scale=3)
    M["tag"] = mat_paint("mk_tag", "#FFE27A", rough=0.6, noise=0.03, scale=8)
    M["boxes"] = [mat_paint("mk_box%d" % i, col, rough=0.64, noise=0.08, scale=6, bump=0.004) for i, col in enumerate(BOX_COLS)]
    M["cartons"] = [mat_paint("mk_cart%d" % i, col, rough=0.7, noise=0.09, scale=4, bump=0.004) for i, col in enumerate(["#C98A3E", "#B87532", "#D9A154", "#2F8E99"])]
    cups, lids = cup_mats(); M["cups"] = cups; M["lids"] = lids
    M["band"] = mat_paint("mk_band", "#F2E2C0", rough=0.55, noise=0.05, scale=20)
    M["label"] = [mat_paint("mk_lab%d" % i, col, rough=0.6, noise=0.04, scale=8) for i, col in enumerate(["#FFF1CF", "#E9C25A", "#B5432E", "#3E7E8C"])]
    return M

def build_market():
    sc = fresh_scene("market"); world_set(sc, "#BFD2F2", 0.30)
    C_M, C_P, C_L, C_FX = coll("SL_mundo"), coll("SL_objetos"), coll("SL_luz"), coll("SL_fx")
    M = market_mats(); rnd = random.Random(11)
    # floor: warm terracotta / cream checker
    plane("mk_floor", (0, 0.2, 0), (26, 26), mat_checker("mk_floor_mat", "#E7B978", "#B85E3C", size=1.15, rough=0.42), c=C_M)
    # walls
    wallc = mat_paint("mk_wall", "#F0D49B", rough=0.82, noise=0.10, scale=2.2, bump=0.02)
    wains = mat_paint("mk_wains", "#2F7A82", rough=0.7, noise=0.08, scale=4)
    box("mk_backwall", (0, 4.9, 1.7), (14, 0.3, 3.6), wallc, c=C_M)
    box("mk_wainscot", (0, 4.72, 0.55), (14, 0.08, 1.1), wains, c=C_M)
    box("mk_rail", (0, 4.66, 1.12), (14, 0.12, 0.1), mat_paint("mk_rail", "#F2E4C4", rough=0.6, noise=0.05), c=C_M)
    box("mk_wall_L", (-5.6, 0.0, 1.7), (0.3, 11, 3.6), wallc, c=C_M)
    box("mk_wall_R", (5.6, 0.0, 1.7), (0.3, 11, 3.6), wallc, c=C_M)
    box("mk_ceil", (0, 0.6, 3.62), (12.5, 10.5, 0.18), mat_paint("mk_ceil", "#254B57", rough=0.8, noise=0.06, scale=2), c=C_M)
    # ceiling beams
    for k in range(4):
        box("mk_beam%d" % k, (0, -3.2 + k * 2.4, 3.44), (11.4, 0.18, 0.2), mat_paint("mk_beam", "#3C6A72", rough=0.7, noise=0.06), c=C_M)
    # side shelves
    shelf_unit(C_P, -1, -2.72, -3.6, 4.15, M, "prod_L", levels=(0.28, 0.86, 1.44, 2.02, 2.6), seed=21)
    shelf_unit(C_P, +1, 2.72, -3.6, 4.15, M, "prod_R", levels=(0.28, 0.86, 1.44, 2.02, 2.6), seed=22)
    # back wall shelves
    shelf_unit(C_P, -1, -1.55, 3.95, 4.55, M, "prod_BL", levels=(0.32, 0.9, 1.48, 2.06, 2.64), prod=False)
    shelf_unit(C_P, +1, 1.55, 3.95, 4.55, M, "prod_BR", levels=(0.32, 0.9, 1.48, 2.06, 2.64), prod=False)
    # back center shelf displayed to camera: custom unit along X at y=4.35
    yy = 4.28
    box("prod_BC_back", (0, 4.62, 1.5), (2.9, 0.06, 2.95), M["shelfback"], c=C_P)
    for li, z in enumerate((0.3, 0.88, 1.46, 2.04, 2.62)):
        box("prod_BC_board%d" % li, (0, yy, z - 0.025), (2.9, 0.5, 0.05), M["wood"], bevel=0.008, c=C_P)
        box("prod_BC_lip%d" % li, (0, yy - 0.26, z + 0.025), (2.9, 0.035, 0.075), M["wdark"], c=C_P)
        xx = -1.32; k = 0
        while xx < 1.28:
            r = rnd.random()
            if r < 0.45:
                hh = 0.21 + rnd.random() * 0.09; ww = 0.17
                box("prod_BC_%d_%02d" % (li, k), (xx, yy - 0.04, z + hh / 2), (ww, 0.16, hh), M["boxes"][rnd.randrange(len(M["boxes"]))], bevel=0.012, c=C_P)
                box("prod_BC_%d_%02d_lb" % (li, k), (xx, yy - 0.128, z + hh * 0.55), (ww * 0.7, 0.012, hh * 0.36), M["label"][rnd.randrange(4)], c=C_P)
                xx += 0.255
            elif r < 0.85:
                hh = 0.135; rr = 0.085
                for dx in (-0.045, 0.045):
                    cyl("prod_BC_%d_%02d" % (li, k), (xx + dx, yy - 0.06, z + hh / 2), rr * 0.82, hh, M["cups"][rnd.randrange(len(M["cups"]))], r2=rr, verts=14, c=C_P)
                    cyl("prod_BC_%d_%02d_b" % (li, k), (xx + dx, yy - 0.06, z + hh * 0.48), rr * 0.94, hh * 0.34, M["band"], r2=rr * 1.03, verts=14, c=C_P)
                    cyl("prod_BC_%d_%02d_l" % (li, k), (xx + dx, yy - 0.06, z + hh * 0.99), rr * 1.05, hh * 0.08, M["lids"][rnd.randrange(len(M["lids"]))], verts=16, c=C_P)
                xx += 0.225
            else:
                hh = 0.26
                box("prod_BC_%d_%02d" % (li, k), (xx, yy - 0.04, z + hh / 2), (0.3, 0.2, hh), M["cartons"][rnd.randrange(len(M["cartons"]))], bevel=0.015, c=C_P)
                xx += 0.34
            k += 1
    # big sign on back wall
    sign_board = mat_paint("mk_signboard", "#B9352C", rough=0.55, noise=0.06, scale=5)
    box("mk_sign", (0, 4.62, 2.92), (3.6, 0.12, 0.62), sign_board, bevel=0.04, c=C_M)
    text("mk_sign_txt", "PUDDING MART", (0, 4.52, 2.92), 0.42, mat_paint("mk_sign_txt", "#FFF2C8", rough=0.4, noise=0.02, scale=9, emit=0.25, emit_col="#FFE7A8"), c=C_M, extrude=0.035)
    # hanging aisle signs
    for k, (sx, sy, label) in enumerate(((-1.35, 1.2, "PUDDING"), (1.35, 2.2, "SALE"), (0.0, -0.4, "1999"))):
        box("mk_hang%d_cord" % k, (sx, sy, 3.02), (0.02, 0.02, 1.0), M["wdark"], c=C_M)
        box("mk_hang%d" % k, (sx, sy, 2.50), (0.95, 0.05, 0.3), mat_paint("mk_hang%d" % k, "#F4E4BE" if k != 1 else "#E8B23A", rough=0.5, noise=0.05, scale=6), bevel=0.03, c=C_M)
        text("mk_hang%d_t" % k, label, (sx, sy - 0.04, 2.50), 0.17, mat_paint("mk_hang%d_t" % k, "#8A2A22" if k != 1 else "#7A2A10", rough=0.5, noise=0), c=C_M, extrude=0.012)
    # lamps
    shade_m = mat_paint("mk_shade", "#2F7A82", rough=0.45, noise=0.04, scale=4, metal=0.2)
    glow_m = mat_glow("mk_glow", "#FFE2A8", 5.0)
    for k, (lx, ly) in enumerate(((-1.25, 0.8), (1.25, 0.8), (0.0, 2.6), (-1.25, -2.0), (1.25, -2.0))):
        pendant(C_L, lx, ly, 3.5, 2.95, shade_m, glow_m, light_energy=120 if k < 3 else 80, r=0.26, name="mk_lamp%d" % k)
    # little bunting flags across the aisle
    flag_cols = ["#D9633A", "#F2C14E", "#3E8A8E", "#F2E4C4", "#B5432E"]
    for k in range(11):
        t = k / 10.0; x = -2.3 + 4.6 * t; z = 3.25 - 0.28 * math.sin(math.pi * t)
        box("mk_flag%d" % k, (x, -0.9, z), (0.17, 0.02, 0.24), mat_paint("mk_flag%d" % k, flag_cols[k % 5], rough=0.6, noise=0.04), rot=(0, math.radians(45), 0), c=C_M)
    # shopping cart (right of hero, S1)
    make_cart(C_P, 1.18, 0.12, 0.0, mats=M, fill=True)
    # stacked cartons and a floor stand near left shelf
    box("mk_floorstand", (-1.55, -0.6, 0.32), (0.7, 0.5, 0.62), mat_paint("mk_stand", "#B5432E", rough=0.6, noise=0.06, scale=5), bevel=0.03, c=C_P)
    text("mk_stand_t", "SALE", (-1.55, -0.87, 0.36), 0.2, mat_paint("mk_stand_t", "#FFE9A8", rough=0.4, noise=0), c=C_P, extrude=0.015)
    for k, (xx, yy, zz) in enumerate(((1.72, -0.55, 0.2), (1.72, -0.52, 0.56), (-1.78, 0.55, 0.18))):
        box("mk_carton%d" % k, (xx, yy, zz), (0.48, 0.38, 0.36), M["cartons"][k % 4], rot=(0, 0, 0.1 * k), bevel=0.02, c=C_P)
    sun_setup(sc, C_L, az=24, el=48, energy=3.3, color=(1.0, 0.84, 0.63))
    # cool rim/fill from front-left
    light_area("mk_fill", (-3.5, -4.5, 3.2), (0, 0.5, 1.2), 260, (0.72, 0.82, 1.0), 4.0, 3.0, c=C_L)
    return sc

def make_cart(c, x, y, z, mats, fill=True, name="cart", seed=5):
    """A supermarket shopping cart in painted metal, with optional pile of cups; faces camera slightly rotated."""
    metal = mat_paint("cart_metal", "#C8D0D6", rough=0.35, noise=0.05, scale=5, metal=0.75)
    dark = mat_paint("cart_dark", "#4A505C", rough=0.45, noise=0.04, scale=5, metal=0.5)
    red = mat_paint("cart_red", "#D94A36", rough=0.45, noise=0.04, scale=5)
    rnd = random.Random(seed); rz = 0.18
    def R(px, py): return (x + px * math.cos(rz) - py * math.sin(rz), y + px * math.sin(rz) + py * math.cos(rz))
    # basket: floor + sides made of vertical rods and horizontal bands
    W, Dp = 0.62, 0.86; z0 = 0.42; h = 0.5
    bx, by = R(0, 0)
    box(name + "_bottom", (bx, by, z0), (W, Dp, 0.035), metal, rot=(0, 0, rz), c=c)
    # basket walls: 5 horizontal rails on four sides + vertical bars
    for side in (-1, 1):
        for k in range(4):
            zz = z0 + 0.1 + k * 0.13
            x1, y1 = R(side * W / 2, 0); box("%s_rail_x%d%d" % (name, side, k), (x1, y1, zz), (0.022, Dp, 0.026), metal, rot=(0, 0, rz), c=c)
            x2, y2 = R(0, side * Dp / 2); box("%s_rail_y%d%d" % (name, side, k), (x2, y2, zz), (W, 0.022, 0.026), metal, rot=(0, 0, rz), c=c)
        for k in range(7):
            u = -1 + 2 * k / 6.0
            x1, y1 = R(side * W / 2, u * Dp / 2); box("%s_vx%d%d" % (name, side, k), (x1, y1, z0 + 0.33), (0.018, 0.018, 0.62), metal, rot=(0, 0, rz), c=c)
            x2, y2 = R(u * W / 2, side * Dp / 2); box("%s_vy%d%d" % (name, side, k), (x2, y2, z0 + 0.33), (0.018, 0.018, 0.62), metal, rot=(0, 0, rz), c=c)
    # handle bars
    hx, hy = R(0, -Dp / 2 - 0.1)
    box(name + "_handle", (hx, hy, 1.02), (W + 0.04, 0.05, 0.05), red, rot=(0, 0, rz), bevel=0.02, c=c)
    for s in (-1, 1):
        ax, ay = R(s * (W / 2 + 0.01), -Dp / 2 - 0.05); box("%s_arm%d" % (name, s), (ax, ay, 0.96), (0.03, 0.03, 0.22), dark, rot=(0, 0, rz), c=c)
        bx2, by2 = R(s * (W / 2 - 0.08), -Dp / 2 + 0.12); box("%s_leg%d" % (name, s), (bx2, by2, 0.26), (0.035, 0.035, 0.38), dark, rot=(0, 0, rz), c=c)
        lx, ly = R(s * (W / 2 - 0.08), -Dp / 2 + 0.1); cyl("%s_wheel%d" % (name, s), (lx, ly, 0.09), 0.085, 0.055, dark, rot=(math.pi / 2, 0, rz), verts=18, c=c)
        lx, ly = R(s * (W / 2 - 0.08), Dp / 2 - 0.1); cyl("%s_wheelb%d" % (name, s), (lx, ly, 0.09), 0.085, 0.055, dark, rot=(math.pi / 2, 0, rz), verts=18, c=c)
    if fill:
        # heap of cups in the basket
        for k in range(22):
            u = rnd.uniform(-0.24, 0.24); v = rnd.uniform(-0.34, 0.34); zz = z0 + 0.08 + rnd.random() * 0.36
            px, py = R(u, v)
            rr = 0.082 + rnd.random() * 0.015
            cyl("%s_cup%02d" % (name, k), (px, py, zz), rr * 0.82, 0.13, mats["cups"][rnd.randrange(len(mats["cups"]))], r2=rr, verts=14, c=c)
            cyl("%s_cup%02d_b" % (name, k), (px, py, zz + 0.005), rr * 0.93, 0.045, mats["band"], r2=rr * 1.02, verts=14, c=c)
            cyl("%s_cup%02d_l" % (name, k), (px, py, zz + 0.066), rr * 1.04, 0.014, mats["lids"][rnd.randrange(len(mats["lids"]))], verts=14, c=c)
        for k in range(3):
            px, py = R(rnd.uniform(-0.15, 0.15), rnd.uniform(-0.25, 0.25))
            box("%s_box%d" % (name, k), (px, py, z0 + 0.58 + k * 0.06), (0.3, 0.2, 0.22), M_b(0), rot=(0, 0, rz + 0.2 * (k - 1)), bevel=0.02, c=c) if False else None

def M_b(i):
    return mat_paint("cart_box", "#E8B23A", rough=0.6, noise=0.08, scale=5)

def build_checkout():
    sc = fresh_scene("checkout"); world_set(sc, "#BFD2F2", 0.28)
    C_M, C_P, C_L, C_FX = coll("SL_mundo"), coll("SL_objetos"), coll("SL_luz"), coll("SL_fx")
    M = market_mats()
    plane("co_floor", (0, 0, 0), (22, 22), mat_checker("co_floor_mat", "#E9D6A8", "#3F7C86", size=0.95, rough=0.4), c=C_M)
    wallc = mat_paint("co_wall", "#EFD39E", rough=0.82, noise=0.11, scale=2.2, bump=0.02)
    wains = mat_paint("co_wains", "#3E7C86", rough=0.7, noise=0.08, scale=4)
    box("co_backwall", (0, 3.3, 1.75), (16, 0.3, 3.7), wallc, c=C_M)
    box("co_wainscot", (0, 3.12, 0.55), (16, 0.08, 1.1), wains, c=C_M)
    box("co_rail", (0, 3.06, 1.12), (16, 0.13, 0.1), mat_paint("co_rail", "#F4E6C6", rough=0.6, noise=0.05), c=C_M)
    box("co_wall_L", (-6.2, 0, 1.75), (0.3, 11, 3.7), wallc, c=C_M)
    box("co_wall_R", (6.2, 0, 1.75), (0.3, 11, 3.7), wallc, c=C_M)
    box("co_ceil", (0, 0.4, 3.75), (13, 11, 0.18), mat_paint("co_ceil", "#284C58", rough=0.8, noise=0.06, scale=2), c=C_M)
    # sign above
    box("co_sign", (0, 3.05, 3.12), (3.8, 0.12, 0.62), mat_paint("co_sign", "#B9352C", rough=0.55, noise=0.06, scale=5), bevel=0.04, c=C_M)
    text("co_sign_t", "PUDDING MART", (0, 2.95, 3.12), 0.43, mat_paint("co_sign_t", "#FFF2C8", rough=0.4, noise=0.02, emit=0.25, emit_col="#FFE7A8"), c=C_M, extrude=0.035)
    # back shelf behind characters, from x=-2.0..2.0
    yy = 2.72
    box("co_shelf_back", (0, 3.05, 1.55), (4.0, 0.06, 3.0), M["shelfback"], c=C_P)
    for li, z in enumerate((0.35, 0.95, 1.55, 2.15, 2.75)):
        box("co_shelf_b%d" % li, (0, yy, z - 0.025), (4.0, 0.5, 0.05), M["wood"], bevel=0.008, c=C_P)
        box("co_shelf_lip%d" % li, (0, yy - 0.26, z + 0.022), (4.0, 0.035, 0.07), M["wdark"], c=C_P)
        xx = -1.82; k = 0; rnd = random.Random(100 + li)
        while xx < 1.78:
            r = rnd.random()
            if r < 0.5:
                hh = 0.2 + rnd.random() * 0.08
                box("co_prod_%d_%02d" % (li, k), (xx, yy - 0.03, z + hh / 2), (0.17, 0.17, hh), M["boxes"][rnd.randrange(len(M["boxes"]))], bevel=0.012, c=C_P)
                box("co_prod_%d_%02d_lb" % (li, k), (xx, yy - 0.128, z + hh * 0.55), (0.11, 0.012, hh * 0.36), M["label"][rnd.randrange(4)], c=C_P)
                xx += 0.26
            elif r < 0.85:
                hh = 0.13; rr = 0.082
                for dx in (-0.042, 0.042):
                    cyl("co_prod_%d_%02d" % (li, k), (xx + dx, yy - 0.05, z + hh / 2), rr * 0.82, hh, M["cups"][rnd.randrange(len(M["cups"]))], r2=rr, verts=14, c=C_P)
                    cyl("co_prod_%d_%02d_l" % (li, k), (xx + dx, yy - 0.05, z + hh * 0.99), rr * 1.05, hh * 0.08, M["lids"][rnd.randrange(len(M["lids"]))], verts=16, c=C_P)
                xx += 0.23
            else:
                box("co_prod_%d_%02d" % (li, k), (xx, yy - 0.03, z + 0.13), (0.3, 0.2, 0.26), M["cartons"][rnd.randrange(len(M["cartons"]))], bevel=0.015, c=C_P)
                xx += 0.34
            k += 1
    # window on back-right wall (sunlight rectangle)
    box("co_win_frame", (2.05, 3.05, 2.28), (1.5, 0.08, 1.3), mat_paint("co_winframe", "#7A4A2A", rough=0.6, noise=0.06), bevel=0.03, c=C_M)
    box("co_win_glow", (2.05, 2.99, 2.28), (1.3, 0.03, 1.1), mat_glow("co_winglow", "#FFE4AC", 2.6), c=C_M)
    box("co_win_bar_v", (2.05, 2.96, 2.28), (0.06, 0.03, 1.1), mat_paint("co_winbar", "#7A4A2A", rough=0.6, noise=0.04), c=C_M)
    box("co_win_bar_h", (2.05, 2.96, 2.28), (1.3, 0.03, 0.06), mat_paint("co_winbar", "#7A4A2A", rough=0.6, noise=0.04), c=C_M)
    # wall clock on back-left
    cyl("co_clock_rim", (-2.35, 3.05, 2.62), 0.34, 0.07, mat_paint("co_clockrim", "#B5432E", rough=0.45, noise=0.03), rot=(math.pi / 2, 0, 0), c=C_M)
    cyl("co_clock_face", (-2.35, 2.995, 2.62), 0.28, 0.035, mat_paint("co_clockface", "#FFF4DC", rough=0.5, noise=0.02), rot=(math.pi / 2, 0, 0), c=C_M)
    box("co_clock_h", (-2.31, 2.96, 2.64), (0.02, 0.02, 0.16), mat_paint("co_clockhand", "#2A2228", rough=0.5, noise=0), rot=(0, 0.5, 0), c=C_M)
    box("co_clock_m", (-2.39, 2.96, 2.67), (0.11, 0.02, 0.022), mat_paint("co_clockhand", "#2A2228", rough=0.5, noise=0), rot=(0, 0.25, 0), c=C_M)
    # counter (characters stand behind it at y~0.72)
    cw = mat_paint("co_front", "#F2DDB0", rough=0.68, noise=0.07, scale=4)
    ctop = mat_paint("co_top", "#2E8A7A", rough=0.42, noise=0.06, scale=5)
    cteal = mat_paint("co_teal", "#2E8A7A", rough=0.6, noise=0.06, scale=5)
    cred = mat_paint("co_red", "#C43B32", rough=0.55, noise=0.05, scale=5)
    box("co_counter", (0, 0.18, 0.46), (3.9, 0.72, 0.92), cw, bevel=0.03, c=C_P)
    box("co_counter_top", (0, 0.16, 0.95), (4.05, 0.86, 0.08), ctop, bevel=0.025, c=C_P)
    for k in range(5):
        box("co_counter_panel%d" % k, (-1.56 + k * 0.78, -0.19, 0.5), (0.62, 0.035, 0.62), cteal, bevel=0.025, c=C_P)
        box("co_counter_in%d" % k, (-1.56 + k * 0.78, -0.215, 0.5), (0.5, 0.02, 0.5), mat_paint("co_inpanel", "#3AA091", rough=0.55, noise=0.06, scale=5), c=C_P)
    box("co_counter_band", (0, -0.2, 0.1), (3.95, 0.04, 0.14), cred, c=C_P)
    # conveyor belt strip on the right half of the counter top
    belt = mat_paint("co_belt", "#2A2A32", rough=0.55, noise=0.22, scale=30, bump=0.0)
    box("co_belt", (0.85, 0.14, 0.996), (1.55, 0.44, 0.022), belt, bevel=0.01, c=C_P)
    for xx in (0.92, 1.56):
        box("co_belt_div%d" % int(xx * 10), (xx, 0.14, 1.0), (0.05, 0.48, 0.035), mat_paint("co_beltmetal", "#C8D0D6", rough=0.35, noise=0.04, metal=0.7), bevel=0.012, c=C_P)
    # cash register left-center
    reg = mat_paint("co_register", "#DDE3E0", rough=0.45, noise=0.05, scale=6)
    regd = mat_paint("co_regdark", "#3A4650", rough=0.45, noise=0.06, scale=6)
    box("co_reg_base", (-0.22, 0.16, 1.07), (0.56, 0.46, 0.16), regd, bevel=0.03, c=C_P)
    box("co_reg_body", (-0.22, 0.22, 1.24), (0.5, 0.34, 0.24), reg, rot=(math.radians(-12), 0, 0), bevel=0.03, c=C_P)
    box("co_reg_screen", (-0.22, 0.035, 1.31), (0.34, 0.025, 0.12), mat_glow("co_regscreen", "#8AF0D0", 2.2), rot=(math.radians(-12), 0, 0), c=C_P)
    rnd = random.Random(3)
    for i in range(4):
        for j in range(3):
            box("co_reg_key_%d_%d" % (i, j), (-0.39 + j * 0.115, 0.04 - i * 0.004, 1.14 + i * 0.03), (0.085, 0.07, 0.035), [mat_paint("co_key_a", "#F2C14E", rough=0.4, noise=0.03), mat_paint("co_key_b", "#E9E2D0", rough=0.4, noise=0.03), mat_paint("co_key_c", "#D9633A", rough=0.4, noise=0.03)][rnd.randrange(3)], rot=(math.radians(-10), 0, 0), bevel=0.01, c=C_P)
    box("co_reg_drawer", (-0.22, -0.09, 1.02), (0.6, 0.06, 0.12), regd, bevel=0.012, c=C_P)
    # coin/candy rack + gum stand on left counter
    for k in range(3):
        box("co_gum%d" % k, (-1.72, 0.06, 1.06 + k * 0.09), (0.2, 0.16, 0.08), mat_paint("co_gumc%d" % k, ["#E8B23A", "#D9633A", "#3E8A8E"][k], rough=0.5, noise=0.04), bevel=0.015, c=C_P)
    # small "CHECKOUT" sign hanging above the counter
    box("co_ch_sign", (0.1, 2.55, 2.9), (1.7, 0.06, 0.28), mat_paint("co_ch_sign", "#F4E4BE", rough=0.5, noise=0.05), bevel=0.03, c=C_M)
    text("co_ch_t", "CHECKOUT", (0.1, 2.5, 2.9), 0.16, mat_paint("co_ch_t", "#8A2A22", rough=0.5, noise=0), c=C_M, extrude=0.012)
    box("co_ch_cord", (0.1, 2.55, 3.25), (0.02, 0.02, 0.42), M["wdark"], c=C_M)
    # lamps
    shade_m = mat_paint("co_shade", "#C43B32", rough=0.45, noise=0.04, scale=4, metal=0.2)
    glow_m = mat_glow("co_glow", "#FFE2A8", 5.0)
    for k, lx in enumerate((-1.3, 0.25, 1.5)):
        pendant(C_L, lx, 0.9, 3.65, 3.05, shade_m, glow_m, light_energy=110, r=0.24, name="co_lamp%d" % k)
    # warm sun + cool fill
    sun_setup(sc, C_L, az=28, el=46, energy=3.2, color=(1.0, 0.84, 0.63))
    light_area("co_fill", (-3.0, -4.0, 3.0), (0, 0.5, 1.2), 220, (0.72, 0.82, 1.0), 4.0, 3.0, c=C_L)
    return sc

def build_garage():
    sc = fresh_scene("garage"); world_set(sc, "#B9C8EA", 0.26)
    C_M, C_P, C_L, C_FX = coll("SL_mundo"), coll("SL_objetos"), coll("SL_luz"), coll("SL_fx")
    concrete = mat_paint("ga_floor", "#9A9384", rough=0.82, noise=0.10, scale=2.2, bump=0.02)
    plane("ga_floor", (0, 0, 0), (16, 16), concrete, c=C_M)
    # painted parking line + oil stain
    box("ga_line", (-1.9, -0.8, 0.004), (0.12, 5.2, 0.008), mat_paint("ga_line", "#E8C15A", rough=0.7, noise=0.08), c=C_M)
    cyl("ga_stain", (1.1, -1.6, 0.005), 0.5, 0.006, mat_paint("ga_stain", "#857C6C", rough=0.6, noise=0.2), c=C_M)
    wallc = mat_paint("ga_wall", "#9C6A48", rough=0.82, noise=0.12, scale=2.4, bump=0.02)
    brick = mat_paint("ga_brick", "#A8563A", rough=0.85, noise=0.1, scale=5)
    box("ga_backwall", (0, 3.6, 1.8), (12, 0.35, 3.7), wallc, c=C_M)
    box("ga_wall_L", (-3.9, 0.3, 1.8), (0.35, 10, 3.7), brick, c=C_M)
    box("ga_wall_R", (3.9, 0.3, 1.8), (0.35, 10, 3.7), brick, c=C_M)
    box("ga_ceil", (0, 0.4, 3.55), (8.2, 8, 0.2), mat_paint("ga_ceil", "#3A3F4A", rough=0.85, noise=0.08, scale=2), c=C_M)
    for k, yy in enumerate((-1.6, 0.2, 2.0)):
        box("ga_joist%d" % k, (0, yy, 3.34), (7.8, 0.18, 0.22), mat_paint("ga_joist", "#5A4034", rough=0.75, noise=0.1, scale=4), c=C_M)
    # garage door on back wall
    door_m = mat_paint("ga_door", "#E8C15A", rough=0.55, noise=0.07, scale=3.5)
    door_d = mat_paint("ga_doord", "#B98E32", rough=0.6, noise=0.07, scale=4)
    box("ga_doorframe", (0.2, 3.38, 1.4), (4.05, 0.14, 2.9), door_d, bevel=0.03, c=C_M)
    for k in range(4):
        box("ga_door_panel%d" % k, (0.2, 3.28, 0.4 + k * 0.63), (3.78, 0.09, 0.56), door_m, bevel=0.035, c=C_M)
        box("ga_door_groove%d" % k, (0.2, 3.22, 0.72 + k * 0.63), (3.8, 0.05, 0.05), door_d, c=C_M)
    for k in range(4):
        box("ga_door_win%d" % k, (-0.9 + k * 0.72, 3.21, 2.38), (0.56, 0.04, 0.24), mat_glow("ga_winglow%d" % k, "#A9D4F2", 1.8), c=C_M)
        box("ga_door_winframe%d" % k, (-0.9 + k * 0.72, 3.2, 2.38), (0.64, 0.035, 0.3), door_d, c=C_M) if False else None
    # shelves right of the door
    wood = mat_paint("ga_shelf", "#B5763E", rough=0.68, noise=0.1, scale=4)
    wdark = mat_paint("ga_shelfd", "#5E3A1E", rough=0.65, noise=0.08, scale=4)
    for li, z in enumerate((0.35, 0.95, 1.55, 2.15, 2.75)):
        box("ga_shelf_b%d" % li, (2.95, 2.95, z), (1.4, 0.55, 0.055), wood, bevel=0.01, c=C_P)
    for k in range(2):
        box("ga_shelf_post%d" % k, (2.28 + k * 1.34, 2.72, 1.55), (0.08, 0.08, 2.9), wdark, c=C_P)
    rnd = random.Random(31)
    boxm = [mat_paint("ga_box%d" % i, col, rough=0.68, noise=0.09, scale=5) for i, col in enumerate(BOX_COLS)]
    for li, z in enumerate((0.35, 0.95, 1.55, 2.15, 2.75)):
        for k in range(4):
            if rnd.random() < 0.25: continue
            xx = 2.42 + k * 0.34 + rnd.uniform(-0.03, 0.03); hh = rnd.uniform(0.18, 0.36)
            box("ga_shelf_item_%d_%d" % (li, k), (xx, 2.92, z + hh / 2 + 0.03), (0.26 + rnd.random() * 0.05, 0.32, hh), boxm[rnd.randrange(len(boxm))], rot=(0, 0, (rnd.random() - 0.5) * 0.2), bevel=0.015, c=C_P)
    # wall pegboard with tools left of the door
    peg = mat_paint("ga_peg", "#D9C39A", rough=0.8, noise=0.08, scale=5)
    box("ga_pegboard", (-2.45, 3.38, 1.95), (1.9, 0.06, 1.15), peg, bevel=0.02, c=C_M)
    tool = mat_paint("ga_tool", "#4A505C", rough=0.4, noise=0.04, scale=6, metal=0.6); toolr = mat_paint("ga_toolr", "#C4442E", rough=0.45, noise=0.05, scale=6)
    for k, (tx, tz, ln) in enumerate(((-3.05, 2.2, 0.55), (-2.7, 2.15, 0.4), (-2.35, 2.2, 0.62), (-2.0, 2.12, 0.45), (-1.72, 2.25, 0.5))):
        box("ga_tool%d" % k, (tx, 3.32, tz), (0.055, 0.04, ln), tool if k % 2 else toolr, rot=(0, 0.12 * (k - 2), 0), c=C_M)
        box("ga_tool_head%d" % k, (tx, 3.31, tz + ln / 2), (0.18, 0.05, 0.1), tool, c=C_M)
    box("ga_tape", (-2.45, 3.32, 1.6), (0.22, 0.06, 0.22), mat_paint("ga_tape", "#E8C15A", rough=0.5, noise=0.04), c=C_M)
    # high window on the left wall (cool light)
    box("ga_win_frame", (-3.68, 0.6, 2.4), (0.08, 1.3, 1.0), wdark, bevel=0.02, c=C_M)
    box("ga_win_glow", (-3.64, 0.6, 2.4), (0.03, 1.12, 0.82), mat_glow("ga_winglowL", "#BFD9F2", 2.2), c=C_M)
    box("ga_win_bar", (-3.6, 0.6, 2.4), (0.03, 0.06, 0.82), wdark, c=C_M)
    # workbench left-front, toolbox, tyres, cartons
    bench = mat_paint("ga_bench", "#8A5A36", rough=0.68, noise=0.1, scale=4)
    box("ga_bench_top", (-2.65, 2.1, 0.95), (1.6, 0.65, 0.08), bench, bevel=0.02, c=C_P)
    for s in (-1, 1):
        box("ga_bench_leg%d" % s, (-2.65 + s * 0.68, 2.1, 0.47), (0.09, 0.55, 0.94), wdark, c=C_P)
    box("ga_toolbox", (-2.95, 2.05, 1.06), (0.55, 0.28, 0.22), toolr, bevel=0.03, c=C_P)
    box("ga_toolbox_handle", (-2.95, 2.05, 1.2), (0.3, 0.06, 0.06), tool, bevel=0.02, c=C_P)
    cyl("ga_paintcan", (-2.2, 2.0, 1.1), 0.12, 0.26, mat_paint("ga_can", "#C8D0D6", rough=0.4, noise=0.06, scale=8, metal=0.5), c=C_P)
    # tyres right-front
    tyre = mat_paint("ga_tyre", "#24242C", rough=0.85, noise=0.12, scale=6, bump=0.02)
    for k in range(3):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.36, minor_radius=0.13, location=(2.85, 0.35, 0.15 + k * 0.25), rotation=(0, 0, k * 0.4))
        o = bpy.context.object; o.name = "ga_tyre%d" % k; o.data.materials.append(tyre); move_to(o, C_P)
    # cartons on floor left, one open with pudding cups
    for k, (cx, cy, cz, rz) in enumerate(((1.55, -0.1, 0.22, 0.12), (1.62, 0.32, 0.22, -0.1), (1.5, 0.05, 0.63, 0.25), (-1.25, 1.2, 0.23, 0.08), (-1.28, 1.62, 0.23, -0.12))):
        m = mat_paint("ga_carton%d" % (k % 3), ["#C98A3E", "#B87532", "#D9A154"][k % 3], rough=0.72, noise=0.1, scale=4)
        box("ga_carton%d" % k, (cx, cy, cz), (0.62, 0.46, 0.44), m, rot=(0, 0, rz), bevel=0.025, c=C_P)
        box("ga_carton%d_label" % k, (cx - 0.08, cy - 0.235, cz), (0.3, 0.02, 0.22), mat_paint("ga_lab", "#F4E6C8", rough=0.6, noise=0.04), rot=(0, 0, rz), c=C_P)
    # giant pudding heap reaching the ceiling (right-center)
    pile_cone("heap", 0.60, 1.75, 1.85, 2.88, y_span=0.90, c=C_P, seed=7, density=0.76)
    # low wooden plinth under heap to hide gaps
    box("ga_heapbase", (0.60, 1.8, 0.04), (3.3, 1.9, 0.08), mat_paint("ga_base", "#6E4A2E", rough=0.8, noise=0.1), c=C_P)
    # hanging work light
    shade_m = mat_paint("ga_shade", "#C43B32", rough=0.45, noise=0.04, scale=4, metal=0.2)
    glow_m = mat_glow("ga_glow", "#FFE2A8", 5.2)
    pendant(C_L, -1.05, 0.1, 3.45, 2.72, shade_m, glow_m, light_energy=150, r=0.28, name="ga_lamp0")
    pendant(C_L, 1.6, 0.0, 3.45, 2.8, shade_m, glow_m, light_energy=90, r=0.22, name="ga_lamp1")
    sun_setup(sc, C_L, az=30, el=44, energy=3.2, color=(1.0, 0.83, 0.62))
    light_area("ga_fill", (-3.2, -4.2, 3.1), (0.3, 0.6, 1.3), 260, (0.70, 0.82, 1.0), 4.0, 3.0, c=C_L)
    return sc

def build_office():
    sc = fresh_scene("office"); world_set(sc, "#BFD2F2", 0.30)
    C_M, C_P, C_L, C_FX = coll("SL_mundo"), coll("SL_objetos"), coll("SL_luz"), coll("SL_fx")
    # parquet-style checker floor
    plane("of_floor", (0, 0, 0), (24, 24), mat_checker("of_floor_mat", "#C08A55", "#A56C3D", size=0.62, rough=0.55), c=C_M)
    plaster = mat_paint("of_plaster", "#EAD7A8", rough=0.84, noise=0.1, scale=2.2, bump=0.02)
    wains = mat_paint("of_wains", "#8A5632", rough=0.66, noise=0.1, scale=3.5)
    box("of_backwall", (0, 3.35, 1.85), (18, 0.32, 3.8), plaster, c=C_M)
    box("of_wainscot", (0, 3.15, 0.56), (18, 0.09, 1.12), wains, c=C_M)
    box("of_rail", (0, 3.09, 1.14), (18, 0.14, 0.11), mat_paint("of_rail", "#C58A52", rough=0.55, noise=0.07), c=C_M)
    for k in range(11):
        box("of_wain_panel%d" % k, (-6.0 + k * 1.2, 3.1, 0.58), (0.06, 0.04, 0.95), mat_paint("of_wain_groove", "#5E3820", rough=0.6, noise=0.06), c=C_M)
    box("of_wall_L", (-6.6, 0, 1.85), (0.32, 12, 3.8), plaster, c=C_M)
    box("of_wall_R", (6.6, 0, 1.85), (0.32, 12, 3.8), plaster, c=C_M)
    box("of_ceil", (0, 0.3, 3.72), (13.4, 12, 0.2), mat_paint("of_ceil", "#E9DCC0", rough=0.85, noise=0.08, scale=2), c=C_M)
    for k in range(4):
        box("of_beam%d" % k, (0, -3 + k * 2.2, 3.56), (13, 0.16, 0.18), wains, c=C_M)
    # window on left-back wall section (x=-3.6) with blinds
    wf = mat_paint("of_winframe", "#6A4226", rough=0.6, noise=0.07)
    box("of_win_frame", (-3.7, 3.13, 2.22), (1.85, 0.09, 1.42), wf, bevel=0.03, c=C_M)
    box("of_win_glow", (-3.7, 3.06, 2.22), (1.62, 0.03, 1.2), mat_glow("of_winglow", "#FFE2A6", 2.4), c=C_M)
    for k in range(9):
        box("of_blind%d" % k, (-3.7, 3.02, 1.66 + k * 0.135), (1.62, 0.035, 0.075), mat_paint("of_blind", "#EFE2C2", rough=0.6, noise=0.05), rot=(math.radians(-18), 0, 0), c=C_M)
    box("of_win_bar", (-3.7, 3.0, 2.22), (0.05, 0.04, 1.2), wf, c=C_M)
    # whiteboard on the right-back wall
    wb = mat_paint("of_board", "#F7F2E4", rough=0.32, noise=0.035, scale=3, spec=0.5)
    wbf = mat_paint("of_boardframe", "#7A4A2A", rough=0.55, noise=0.08, scale=5)
    box("of_board_frame", (2.35, 3.11, 2.12), (3.25, 0.09, 1.72), wbf, bevel=0.03, c=C_M)
    box("of_board", (2.35, 3.045, 2.14), (3.02, 0.035, 1.5), wb, c=C_M)
    box("of_board_tray", (2.35, 2.96, 1.36), (2.8, 0.14, 0.06), wbf, bevel=0.02, c=C_M)
    for k, cx in enumerate((1.3, 1.55, 2.9)):
        box("of_marker%d" % k, (cx, 2.95, 1.41), (0.16, 0.045, 0.045), mat_paint("of_marker%d" % k, ["#C43B32", "#2F6EA8", "#2E8A5A"][k], rough=0.45, noise=0.03), bevel=0.012, c=C_M)
    # desk (left zone, x=-2.1, y=0.2) - characters behind at y~0.78
    desk = mat_paint("of_desk", "#A8673C", rough=0.55, noise=0.1, scale=3.5)
    deskd = mat_paint("of_deskd", "#6E3F22", rough=0.6, noise=0.08, scale=4)
    box("of_desk_top", (-2.1, 0.22, 0.87), (2.35, 0.82, 0.08), desk, bevel=0.025, c=C_P)
    for s in (-1, 1):
        box("of_desk_side%d" % s, (-2.1 + s * 1.06, 0.22, 0.43), (0.12, 0.72, 0.86), deskd, bevel=0.02, c=C_P)
    box("of_desk_drawer", (-2.72, -0.16, 0.62), (0.62, 0.06, 0.48), deskd, bevel=0.02, c=C_P)
    box("of_desk_drawer2", (-2.72, -0.2, 0.62), (0.5, 0.035, 0.36), desk, bevel=0.02, c=C_P)
    box("of_desk_handle", (-2.72, -0.235, 0.68), (0.22, 0.04, 0.045), mat_paint("of_metal", "#D9DEE2", rough=0.35, noise=0.03, metal=0.7), bevel=0.015, c=C_P)
    # CRT computer on desk (left)
    beige = mat_paint("of_beige", "#E5D6AE", rough=0.5, noise=0.06, scale=5)
    beiged = mat_paint("of_beiged", "#B9A678", rough=0.55, noise=0.06, scale=5)
    box("of_crt_base", (-2.92, 0.34, 0.985), (0.42, 0.38, 0.12), beige, bevel=0.03, c=C_P)
    box("of_crt_body", (-2.92, 0.38, 1.22), (0.5, 0.44, 0.42), beige, rot=(math.radians(-4), 0, 0.06), bevel=0.035, c=C_P)
    box("of_crt_screen", (-2.92, 0.155, 1.23), (0.37, 0.03, 0.28), mat_glow("of_crtscreen", "#5FD0C0", 1.9), rot=(math.radians(-4), 0, 0.06), c=C_P)
    box("of_crt_glass", (-2.92, 0.15, 1.23), (0.39, 0.018, 0.30), mat_paint("of_crtglass", "#2A3E46", rough=0.15, noise=0.0, spec=0.8), rot=(math.radians(-4), 0, 0.06), c=C_P) if False else None
    box("of_keyboard", (-2.8, -0.05, 0.925), (0.58, 0.25, 0.045), beige, rot=(0, 0, 0.05), bevel=0.02, c=C_P)
    for r in range(3):
        for c in range(9):
            box("of_key_%d_%d" % (r, c), (-3.05 + c * 0.058, -0.11 + r * 0.052, 0.955), (0.04, 0.04, 0.02), beiged, rot=(0, 0, 0.05), c=C_P)
    # mug, papers, pen cup, desk lamp
    cyl("of_mug", (-2.2, -0.1, 0.99), 0.065, 0.14, mat_paint("of_mug", "#C43B32", rough=0.4, noise=0.04), c=C_P)
    box("of_paper1", (-1.78, 0.12, 0.915), (0.32, 0.44, 0.012), mat_paint("of_paper", "#FBF4E2", rough=0.7, noise=0.03), rot=(0, 0, 0.18), c=C_P)
    box("of_paper2", (-1.62, 0.0, 0.925), (0.3, 0.4, 0.012), mat_paint("of_paper2", "#F4E4BE", rough=0.7, noise=0.03), rot=(0, 0, -0.12), c=C_P)
    box("of_pen", (-1.95, -0.16, 0.925), (0.02, 0.22, 0.02), mat_paint("of_pen", "#2F6EA8", rough=0.4, noise=0), rot=(0, 0, 0.6), c=C_P)
    cyl("of_pencup", (-1.5, 0.34, 0.98), 0.07, 0.14, mat_paint("of_pencup", "#2E8A5A", rough=0.5, noise=0.04), c=C_P)
    for k, (ax, ay) in enumerate(((0.04, 0.03), (-0.03, 0.04), (0.01, -0.03))):
        box("of_pencil%d" % k, (-1.5 + ax, 0.34 + ay, 1.1), (0.022, 0.022, 0.24), mat_paint("of_pen%d" % k, ["#E8B23A", "#C43B32", "#3E8A8E"][k], rough=0.45, noise=0), rot=(0.12 * k, 0.1, 0), c=C_P)
    # banker lamp
    lampm = mat_paint("of_lampm", "#2E8A5A", rough=0.4, noise=0.04, scale=5, metal=0.2)
    cyl("of_lamp_base", (-1.35, 0.36, 0.93), 0.1, 0.04, lampm, c=C_P)
    box("of_lamp_arm", (-1.35, 0.36, 1.08), (0.035, 0.035, 0.3), mat_paint("of_lampbrass", "#D9A84A", rough=0.3, noise=0.03, metal=0.8), c=C_P)
    box("of_lamp_shade", (-1.35, 0.26, 1.23), (0.26, 0.2, 0.09), lampm, rot=(math.radians(18), 0, 0), bevel=0.025, c=C_P)
    light_point("of_lamp_pt", (-1.35, 0.18, 1.16), 22, (1.0, 0.78, 0.48), 0.12, c=C_L)
    # PC tower on floor next to desk
    box("of_tower", (-3.42, 0.5, 0.28), (0.2, 0.46, 0.56), beige, bevel=0.02, c=C_P)
    box("of_tower_slot", (-3.42, 0.26, 0.44), (0.13, 0.02, 0.035), beiged, c=C_P)
    # side table / filing cabinet right back under the board, and plant far right
    metalcab = mat_paint("of_cab", "#6E7E88", rough=0.5, noise=0.06, scale=5, metal=0.3)
    box("of_cabinet", (4.35, 2.7, 0.55), (0.9, 0.6, 1.1), metalcab, bevel=0.025, c=C_P)
    for k in range(3):
        box("of_cab_drawer%d" % k, (4.35, 2.39, 0.28 + k * 0.34), (0.78, 0.035, 0.28), mat_paint("of_cab_d", "#8496A0", rough=0.45, noise=0.05, scale=5, metal=0.3), bevel=0.02, c=C_P)
        box("of_cab_handle%d" % k, (4.35, 2.36, 0.28 + k * 0.34), (0.26, 0.035, 0.04), mat_paint("of_metal", "#D9DEE2", rough=0.35, noise=0.03, metal=0.7), bevel=0.012, c=C_P)
    # potted plant far right corner
    cyl("of_pot", (5.1, 2.55, 0.28), 0.26, 0.56, mat_paint("of_pot", "#B5523A", rough=0.6, noise=0.07), r2=0.34, c=C_P)
    leafm = mat_paint("of_leaf", "#3E8A52", rough=0.65, noise=0.1, scale=5)
    leafm2 = mat_paint("of_leaf2", "#2F6E48", rough=0.65, noise=0.1, scale=5)
    rnd = random.Random(4)
    for k in range(10):
        ang = k * 0.7 + rnd.uniform(-0.2, 0.2); ln = 0.55 + rnd.uniform(0, 0.35); tx = 5.1 + math.cos(ang) * 0.35; ty = 2.55 + math.sin(ang) * 0.3
        box("of_leaf%d" % k, (tx, ty, 0.72 + ln * 0.4), (0.26, 0.05, ln), leafm if k % 2 else leafm2, rot=(rnd.uniform(-0.5, 0.5), rnd.uniform(0.4, 0.9), ang), c=C_P)
    # wall clock between zones
    cyl("of_clock_rim", (0.05, 3.11, 2.72), 0.3, 0.07, mat_paint("of_clockrim", "#B5432E", rough=0.45, noise=0.03), rot=(math.pi / 2, 0, 0), c=C_M)
    cyl("of_clock_face", (0.05, 3.05, 2.72), 0.25, 0.035, mat_paint("of_clockface", "#FFF4DC", rough=0.5, noise=0.02), rot=(math.pi / 2, 0, 0), c=C_M)
    box("of_clock_h", (0.09, 3.02, 2.74), (0.02, 0.02, 0.14), mat_paint("of_clockhand", "#2A2228", rough=0.5, noise=0), rot=(0, 0.5, 0), c=C_M)
    box("of_clock_m", (0.0, 3.02, 2.77), (0.1, 0.02, 0.022), mat_paint("of_clockhand", "#2A2228", rough=0.5, noise=0), rot=(0, 0.2, 0), c=C_M)
    # framed certificates / posters left-back
    for k, (px, pz, pw, ph, pm) in enumerate(((-5.5, 2.25, 0.7, 0.9, "cert"), (-4.7, 2.35, 0.55, 0.7, "poster"), (-0.95, 2.45, 0.62, 0.8, "poster2"))):
        pass
    # pendant lamps
    shade_m = mat_paint("of_shade", "#2E6E7A", rough=0.45, noise=0.04, scale=4, metal=0.2)
    glow_m = mat_glow("of_glow", "#FFE2A8", 5.0)
    for k, lx in enumerate((-2.1, 0.05, 2.35)):
        pendant(C_L, lx, 1.1, 3.68, 3.05, shade_m, glow_m, light_energy=150, r=0.26, name="of_lamp%d" % k)
    sun_setup(sc, C_L, az=26, el=46, energy=3.1, color=(1.0, 0.84, 0.63))
    light_area("of_fill", (-3.4, -4.2, 3.1), (-1.6, 0.6, 1.2), 240, (0.72, 0.82, 1.0), 4.0, 3.0, c=C_L)
    light_area("of_fill_r", (3.6, -4.2, 3.1), (2.2, 0.6, 1.3), 220, (0.80, 0.86, 1.0), 4.0, 3.0, c=C_L)
    return sc

def build_charity():
    sc = fresh_scene("charity"); world_set(sc, "#BFD2F2", 0.30)
    C_M, C_P, C_L, C_FX = coll("SL_mundo"), coll("SL_objetos"), coll("SL_luz"), coll("SL_fx")
    # wood floor planks via stripes
    plane("ch_floor", (0, 0, 0), (26, 26), mat_stripes("ch_floormat", "#BC824C", "#A86C3C", axis="X", period=0.34, rough=0.55), c=C_M)
    wallc = mat_paint("ch_wall", "#F2DEB6", rough=0.84, noise=0.10, scale=2.2, bump=0.02)
    wains = mat_paint("ch_wains", "#3E8A86", rough=0.7, noise=0.08, scale=4)
    box("ch_backwall", (0, 3.4, 1.9), (18, 0.32, 3.9), wallc, c=C_M)
    box("ch_wainscot", (0, 3.2, 0.58), (18, 0.09, 1.16), wains, c=C_M)
    box("ch_rail", (0, 3.14, 1.18), (18, 0.14, 0.11), mat_paint("ch_rail", "#F4E6C6", rough=0.6, noise=0.05), c=C_M)
    box("ch_wall_L", (-6.4, 0, 1.9), (0.32, 12, 3.9), wallc, c=C_M)
    box("ch_wall_R", (6.4, 0, 1.9), (0.32, 12, 3.9), wallc, c=C_M)
    box("ch_ceil", (0, 0.3, 3.82), (13.2, 12, 0.2), mat_paint("ch_ceil", "#3A5E66", rough=0.85, noise=0.08, scale=2), c=C_M)
    for k in range(4):
        box("ch_beam%d" % k, (0, -2.8 + k * 2.2, 3.64), (13, 0.18, 0.2), mat_paint("ch_beam", "#7A5636", rough=0.7, noise=0.08), c=C_M)
    # big sunny window left side of back wall
    wf = mat_paint("ch_winframe", "#7A4A2A", rough=0.6, noise=0.07)
    box("ch_win_frame", (-2.9, 3.2, 2.25), (1.7, 0.1, 1.55), wf, bevel=0.03, c=C_M)
    box("ch_win_glow", (-2.9, 3.12, 2.25), (1.48, 0.03, 1.33), mat_glow("ch_winglow", "#FFE7B4", 2.8), c=C_M)
    box("ch_win_bar_v", (-2.9, 3.08, 2.25), (0.06, 0.04, 1.33), wf, c=C_M)
    box("ch_win_bar_h", (-2.9, 3.08, 2.25), (1.48, 0.04, 0.06), wf, c=C_M)
    # curtain panels
    cur = mat_paint("ch_curtain", "#D9633A", rough=0.8, noise=0.08, scale=4)
    for s in (-1, 1):
        box("ch_curtain%d" % s, (-2.9 + s * 1.0, 3.06, 2.25), (0.3, 0.06, 1.85), cur, rot=(0, 0, 0.06 * s), c=C_M)
    # banner across the top
    ban = mat_paint("ch_banner", "#FBF1D8", rough=0.7, noise=0.05, scale=4)
    red = mat_paint("ch_banner_red", "#C43B32", rough=0.6, noise=0.05, scale=5)
    box("ch_banner", (0.6, 3.12, 2.70), (5.0, 0.06, 0.62), ban, rot=(0, 0, -0.012), bevel=0.03, c=C_M)
    box("ch_banner_edge_l", (-1.88, 3.08, 2.70), (0.09, 0.07, 0.66), red, bevel=0.02, c=C_M)
    box("ch_banner_edge_r", (3.08, 3.08, 2.70), (0.09, 0.07, 0.66), red, bevel=0.02, c=C_M)
    text("ch_banner_t", "CHARITY DRIVE", (0.6, 3.05, 2.71), 0.36, red, c=C_M, extrude=0.02)
    # hearts on banner
    for k, hx in enumerate((-1.35, 2.55)):
        text("ch_heart%d" % k, "<3", (hx, 3.05, 3.05), 0.28, red, c=C_M, extrude=0.02)
    # bunting flags along the top
    fcols = ["#D9633A", "#F2C14E", "#3E8A8E", "#F2E4C4", "#B5432E", "#7A4A8C"]
    for k in range(15):
        t = k / 14.0; x = -4.6 + 10.2 * t; z = 3.42 - 0.36 * math.sin(math.pi * t)
        box("ch_flag%d" % k, (x, 2.8, z), (0.2, 0.025, 0.28), mat_paint("ch_flagm%d" % k, fcols[k % 6], rough=0.6, noise=0.04), rot=(0, math.radians(45), 0), c=C_M)
    # long table in front of characters (y=0.15, top z=0.86)
    oak = mat_paint("ch_oak", "#B06A3C", rough=0.55, noise=0.1, scale=3.5)
    oakd = mat_paint("ch_oakd", "#6E3F22", rough=0.6, noise=0.08, scale=4)
    box("ch_table_top", (0.75, 0.1, 0.86), (3.7, 0.85, 0.085), oak, bevel=0.03, c=C_P)
    box("ch_table_cloth", (0.75, -0.28, 0.62), (3.3, 0.035, 0.44), mat_paint("ch_cloth", "#C43B32", rough=0.75, noise=0.06, scale=5), c=C_P)
    text("ch_cloth_t", "PUDDING FOR GOOD", (0.75, -0.305, 0.64), 0.16, mat_paint("ch_cloth_t", "#FFE9B8", rough=0.5, noise=0.02), c=C_P, extrude=0.012)
    for s in (-1, 1):
        box("ch_table_leg%d" % s, (0.75 + s * 1.62, 0.1, 0.42), (0.13, 0.68, 0.84), oakd, bevel=0.02, c=C_P)
    box("ch_table_stretcher", (0.75, 0.1, 0.3), (3.2, 0.08, 0.1), oakd, c=C_P)
    # boxes of pudding on the table and floor
    rnd = random.Random(41)
    boxmats = [mat_paint("ch_boxm%d" % i, col, rough=0.66, noise=0.09, scale=5) for i, col in enumerate(["#C98A3E", "#B87532", "#D9A154", "#E8B23A"])]
    labels = mat_paint("ch_boxlab", "#F6ECD4", rough=0.65, noise=0.04, scale=5)
    for k, (bx, by, bz, rz, w) in enumerate(((0.0, 0.05, 1.04, 0.08, 0.48), (0.52, 0.1, 1.03, -0.1, 0.44), (0.22, 0.12, 1.34, 0.2, 0.4), (1.75, 0.06, 1.04, 0.1, 0.5), (1.66, 0.1, 1.36, -0.12, 0.44))):
        box("ch_tbox%d" % k, (bx, by, bz), (w, 0.36, 0.34), boxmats[k % 4], rot=(0, 0, rz), bevel=0.025, c=C_P)
        box("ch_tbox%d_lab" % k, (bx, by - 0.19, bz), (w * 0.6, 0.02, 0.17), labels, rot=(0, 0, rz), c=C_P)
        text("ch_tbox%d_t" % k, "PUDDING", (bx, by - 0.205, bz), 0.065, mat_paint("ch_tbox_t", "#7A3418", rough=0.5, noise=0), rot=(math.pi / 2, 0, rz), c=C_P, extrude=0.004)
    # floor stacks of cartons both sides
    for k, (bx, by, bz, rz) in enumerate(((-1.55, 0.3, 0.22, 0.1), (-1.55, 0.32, 0.64, -0.08), (-1.05, 0.55, 0.22, 0.05), (2.85, 0.3, 0.22, -0.1), (2.85, 0.32, 0.64, 0.07), (2.85, 0.2, 1.06, 0.0))):
        box("ch_fbox%d" % k, (bx, by, bz), (0.66, 0.46, 0.4), boxmats[k % 4], rot=(0, 0, rz), bevel=0.025, c=C_P)
        box("ch_fbox%d_lab" % k, (bx, by - 0.24, bz), (0.36, 0.02, 0.2), labels, rot=(0, 0, rz), c=C_P)
    # barcode paper rolls & loose sheets on the table, plus a pyramid of cups
    pm = mat_paint("ch_paper", "#FBF6E8", rough=0.7, noise=0.04, scale=8)
    for k, (px, py, pw, pd, rz) in enumerate(((1.1, 0.04, 0.42, 0.3, 0.3), (1.3, 0.14, 0.36, 0.26, -0.2), (-0.35, 0.06, 0.36, 0.28, 0.15))):
        box("ch_paper%d" % k, (px, py, 0.915 + k * 0.004), (pw, pd, 0.012), pm, rot=(0, 0, rz), c=C_P)
        for s in range(6):
            box("ch_paper%d_bar%d" % (k, s), (px + (s - 2.5) * 0.035 * math.cos(rz), py + (s - 2.5) * 0.035 * math.sin(rz), 0.925 + k * 0.004), (0.014, 0.18, 0.006), mat_paint("ch_barcode", "#221E26", rough=0.6, noise=0), rot=(0, 0, rz), c=C_P)
    cups, lids = cup_mats()
    band = mat_paint("ch_band", "#F2E2C0", rough=0.55, noise=0.05, scale=20)
    for i in range(5):
        for j in range(3 - i // 2):
            cx = 2.25 + (j - 0.6) * 0.2 + (i % 2) * 0.08; cz = 0.92 + i * 0.13
            rr = 0.085
            cyl("ch_stackcup_%d_%d" % (i, j), (cx, 0.1, cz + 0.06), rr * 0.82, 0.13, cups[(i + j) % len(cups)], r2=rr, verts=14, c=C_P)
            cyl("ch_stackcup_%d_%d_l" % (i, j), (cx, 0.1, cz + 0.13), rr * 1.05, 0.014, lids[(i + j) % len(lids)], verts=14, c=C_P)
    # posters on wall right side: heart / PUDDING
    for k, (px, pz, pm2, tx) in enumerate(((3.6, 2.45, "#F4E4BE", "GIVE"), (4.4, 2.35, "#E8B23A", "SHARE"))):
        box("ch_poster%d" % k, (px, 3.1, pz), (0.62, 0.05, 0.8), mat_paint("ch_poster%d" % k, pm2, rough=0.6, noise=0.05), bevel=0.02, c=C_M)
        text("ch_poster%d_t" % k, tx, (px, 3.06, pz + 0.08), 0.19, red, c=C_M, extrude=0.012)
    # hanging lamps
    shade_m = mat_paint("ch_shade", "#3E8A86", rough=0.45, noise=0.04, scale=4, metal=0.2)
    glow_m = mat_glow("ch_glow", "#FFE2A8", 5.0)
    for k, lx in enumerate((-1.7, 0.65, 2.8)):
        pendant(C_L, lx, 1.0, 3.74, 3.08, shade_m, glow_m, light_energy=150, r=0.26, name="ch_lamp%d" % k)
    sun_setup(sc, C_L, az=24, el=46, energy=3.3, color=(1.0, 0.85, 0.64))
    light_area("ch_fill", (-3.4, -4.2, 3.1), (0.3, 0.6, 1.2), 250, (0.74, 0.83, 1.0), 4.0, 3.0, c=C_L)
    return sc

BUILDERS = {"market": build_market, "checkout": build_checkout, "garage": build_garage, "office": build_office, "charity": build_charity}
if __name__ == "__main__":
    sc = BUILDERS[WHICH]()
    for f in bpy.data.fonts:  # embed fonts so the set renders the same signs on any runner
        if f.filepath not in ("<builtin>", ""):
            try: f.pack()
            except Exception as e: print("font pack failed", f.name, e)
    save_blend(os.path.join(SETS, "set_%s.blend" % WHICH))
