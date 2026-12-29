"""pghelp.py - shared Blender helpers for Pudding Guy 1999 (painted primitives, text, camera, puppet cards)."""
import bpy, bmesh, math, json, os, sys, random
from mathutils import Vector, Euler, Matrix

PUD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(PUD, "work")
CARDS = os.path.join(WORK, "cards")
SETS = os.path.join(WORK, "sets")
SHOTS = os.path.join(WORK, "shots")
_FDIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "fonts")
def _font(fn):
    for p in (os.path.join(_FDIR, fn), os.path.join("/usr/share/fonts/truetype/dejavu", fn)):
        if os.path.exists(p): return p
    return None
FONT_B = _font("DejaVuSans-Bold.ttf")
FONT_R = _font("DejaVuSans.ttf")
FONT_SERIF = _font("DejaVuSerif-Bold.ttf")

def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def H(h):
    """'#RRGGBB' -> linear RGB tuple"""
    h = h.lstrip("#"); return tuple(lin(int(h[i:i + 2], 16) / 255.0) for i in (0, 2, 4))

def shade(c, k):
    if isinstance(c, str): c = H(c)
    return tuple(max(0.0, min(1.0, v * k)) for v in c)

def mat_paint(name, col, rough=0.72, noise=0.07, scale=4.0, metal=0.0, emit=0.0, emit_col=None, spec=0.35, bump=0.012):
    """Painterly principled material: color with low-frequency value variation and fine bump."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    N = nt.nodes.new; L = nt.links.new
    out = N("ShaderNodeOutputMaterial"); b = N("ShaderNodeBsdfPrincipled")
    L(b.outputs[0], out.inputs[0])
    base = H(col) if isinstance(col, str) else col
    b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    try: b.inputs["Specular IOR Level"].default_value = spec
    except Exception: pass
    if emit > 0:
        b.inputs["Base Color"].default_value = (*base, 1)
        ec = H(emit_col) if isinstance(emit_col, str) else (emit_col or base)
        try: b.inputs["Emission Color"].default_value = (*ec, 1); b.inputs["Emission Strength"].default_value = emit
        except Exception:
            try: b.inputs["Emission"].default_value = (*ec, 1); b.inputs["Emission Strength"].default_value = emit
            except Exception: pass
        return m
    if noise > 0:
        tc = N("ShaderNodeTexCoord"); tx = N("ShaderNodeTexNoise")
        tx.inputs["Scale"].default_value = scale; tx.inputs["Detail"].default_value = 4.0; tx.inputs["Roughness"].default_value = 0.62
        L(tc.outputs["Object"], tx.inputs["Vector"])
        mr = N("ShaderNodeMapRange"); mr.inputs[1].default_value = 0.32; mr.inputs[2].default_value = 0.68; mr.inputs[3].default_value = 0.0; mr.inputs[4].default_value = 1.0; L(tx.outputs[0], mr.inputs[0])
        mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MIX"; L(mr.outputs[0], mx.inputs[0])
        mx.inputs[6].default_value = (*shade(base, 0.80), 1); mx.inputs[7].default_value = (*shade(base, 1.14), 1)
        L(mx.outputs[2], b.inputs["Base Color"])
        if bump > 0:
            bp = N("ShaderNodeBump"); bp.inputs["Strength"].default_value = min(0.6, noise * 4.0); bp.inputs["Distance"].default_value = bump
            L(tx.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], b.inputs["Normal"])
    else:
        b.inputs["Base Color"].default_value = (*base, 1)
    return m

def mat_glow(name, col, strength=4.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    N = nt.nodes.new; L = nt.links.new
    out = N("ShaderNodeOutputMaterial"); e = N("ShaderNodeEmission"); e.inputs["Color"].default_value = (*H(col), 1); e.inputs["Strength"].default_value = strength
    L(e.outputs[0], out.inputs[0]); return m

def mat_checker(name, c1, c2, size=1.0, rough=0.5, noise=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    N = nt.nodes.new; L = nt.links.new
    out = N("ShaderNodeOutputMaterial"); b = N("ShaderNodeBsdfPrincipled"); L(b.outputs[0], out.inputs[0])
    tc = N("ShaderNodeNewGeometry"); mp = N("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.0 / size, 1.0 / size, 1.0 / size); L(tc.outputs["Position"], mp.inputs[0])
    ch = N("ShaderNodeTexChecker"); ch.inputs["Color1"].default_value = (*H(c1), 1); ch.inputs["Color2"].default_value = (*H(c2), 1); ch.inputs["Scale"].default_value = 1.0
    L(mp.outputs[0], ch.inputs["Vector"]); L(ch.outputs[0], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    return m

def mat_stripes(name, c1, c2, axis="Z", period=0.3, rough=0.7):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    N = nt.nodes.new; L = nt.links.new
    out = N("ShaderNodeOutputMaterial"); b = N("ShaderNodeBsdfPrincipled"); L(b.outputs[0], out.inputs[0])
    tc = N("ShaderNodeNewGeometry"); sep = N("ShaderNodeSeparateXYZ"); L(tc.outputs["Position"], sep.inputs[0])
    mul = N("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = 1.0 / period; L(sep.outputs[axis], mul.inputs[0])
    fr = N("ShaderNodeMath"); fr.operation = "FRACT"; L(mul.outputs[0], fr.inputs[0])
    gt = N("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.5; L(fr.outputs[0], gt.inputs[0])
    mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; L(gt.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = (*H(c1), 1); mx.inputs[7].default_value = (*H(c2), 1)
    L(mx.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    return m

# ---------------------------------------------------------------- primitives
def coll(name, sc=None):
    sc = sc or bpy.context.scene
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name); sc.collection.children.link(c)
    return c

def move_to(ob, c):
    for old in list(ob.users_collection): old.objects.unlink(ob)
    c.objects.link(ob)

def box(name, loc, size, mat, rot=(0, 0, 0), bevel=0.0, c=None, smooth=False):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    ob = bpy.context.object; ob.name = name; ob.scale = size
    if mat is not None: ob.data.materials.append(mat)
    if bevel > 0:
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        md = ob.modifiers.new("bevel", "BEVEL"); md.width = bevel; md.segments = 2
        try: md.limit_method = "ANGLE"
        except Exception: pass
    if c is not None: move_to(ob, c)
    if smooth:
        for p in ob.data.polygons: p.use_smooth = True
    return ob

def cyl(name, loc, r, depth, mat, rot=(0, 0, 0), verts=24, r2=None, c=None, smooth=True, bevel=0.0):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r2, depth=depth, location=loc, rotation=rot)
    ob = bpy.context.object; ob.name = name
    if mat is not None: ob.data.materials.append(mat)
    if smooth:
        for p in ob.data.polygons: p.use_smooth = True
    if bevel > 0:
        md = ob.modifiers.new("bevel", "BEVEL"); md.width = bevel; md.segments = 2
    if c is not None: move_to(ob, c)
    return ob

def sphere(name, loc, r, mat, scale=(1, 1, 1), c=None, seg=24, rings=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, radius=r, location=loc)
    ob = bpy.context.object; ob.name = name; ob.scale = scale
    if mat is not None: ob.data.materials.append(mat)
    for p in ob.data.polygons: p.use_smooth = True
    if c is not None: move_to(ob, c)
    return ob

def plane(name, loc, size, mat, rot=(0, 0, 0), c=None):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot)
    ob = bpy.context.object; ob.name = name; ob.scale = (size[0], size[1], 1)
    if mat is not None: ob.data.materials.append(mat)
    if c is not None: move_to(ob, c)
    return ob

def text(name, body, loc, size, mat, rot=(math.pi / 2, 0, 0), extrude=0.012, align="CENTER", font=None, c=None, bevel=0.0, spacing=1.0):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body; cu.size = size; cu.align_x = align; cu.align_y = "CENTER"; cu.extrude = extrude
    cu.space_character = spacing
    fp = font or FONT_B
    if fp and os.path.exists(fp):
        try: cu.font = bpy.data.fonts.load(fp)
        except Exception: pass
    ob = bpy.data.objects.new(name, cu); (c or bpy.context.scene.collection).objects.link(ob)
    ob.location = loc; ob.rotation_euler = rot
    if mat is not None: cu.materials.append(mat)
    if bevel > 0:
        cu.bevel_depth = bevel; cu.bevel_resolution = 2
    return ob

def light_point(name, loc, energy, col=(1.0, 0.78, 0.52), radius=0.25, c=None):
    ld = bpy.data.lights.new(name, "POINT"); ld.energy = energy; ld.color = col; ld.shadow_soft_size = radius
    ob = bpy.data.objects.new(name, ld); (c or bpy.context.scene.collection).objects.link(ob); ob.location = loc; return ob

def light_area(name, loc, target, energy, col=(1.0, 0.82, 0.62), size=2.0, size_y=None, c=None):
    ld = bpy.data.lights.new(name, "AREA"); ld.energy = energy; ld.color = col; ld.shape = "RECTANGLE"; ld.size = size; ld.size_y = size_y or size
    ob = bpy.data.objects.new(name, ld); (c or bpy.context.scene.collection).objects.link(ob); ob.location = loc
    d = Vector(target) - Vector(loc); ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); return ob

def light_spot(name, loc, target, energy, col=(1.0, 0.8, 0.58), size=0.6, angle=50, blend=0.45, c=None):
    ld = bpy.data.lights.new(name, "SPOT"); ld.energy = energy; ld.color = col; ld.shadow_soft_size = size; ld.spot_size = math.radians(angle); ld.spot_blend = blend
    ob = bpy.data.objects.new(name, ld); (c or bpy.context.scene.collection).objects.link(ob); ob.location = loc
    d = Vector(target) - Vector(loc); ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); return ob

def make_camera(name, loc, target, lens=38.0, sc=None):
    sc = sc or bpy.context.scene
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 24.0
    cd.clip_start = 0.05; cd.clip_end = 200.0
    ob = bpy.data.objects.new(name, cd); sc.collection.objects.link(ob); ob.location = loc
    set_cam_look(ob, target); sc.camera = ob; return ob

def set_cam_look(ob, target):
    d = Vector(target) - ob.location; ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

def look_keys(cam, keys, interp="BEZIER"):
    """keys: list of (frame, loc, target, lens). Sets camera location, rotation (via target) and lens keyframes."""
    for (fr, loc, target, lens) in keys:
        cam.location = loc; set_cam_look(cam, target); cam.data.lens = lens
        cam.keyframe_insert("location", frame=fr); cam.keyframe_insert("rotation_euler", frame=fr); cam.data.keyframe_insert("lens", frame=fr)
    # make fcurves smooth (auto-clamped handles)
    for ad in (cam.animation_data, cam.data.animation_data):
        if not ad or not ad.action: continue
        try: fcs = [fc for l in ad.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
        except Exception: fcs = list(getattr(ad.action, "fcurves", []))
        for fc in fcs:
            for kp in fc.keyframe_points: kp.interpolation = interp; kp.handle_left_type = "AUTO_CLAMPED"; kp.handle_right_type = "AUTO_CLAMPED"
            try: fc.update()
            except Exception: pass

def bell(u):
    """0..1 -> 0..1 smooth bell (speed peaks once): integral of sin^2(pi t)."""
    u = max(0.0, min(1.0, u)); return u - math.sin(2 * math.pi * u) / (2 * math.pi)

def proj(cam, p, sc=None):
    from bpy_extras.object_utils import world_to_camera_view
    sc = sc or bpy.context.scene
    c = world_to_camera_view(sc, cam, Vector(p)); return (c.x, 1.0 - c.y)

# ---------------------------------------------------------------- puppet cards
_META = None
def meta():
    global _META
    if _META is None:
        _META = json.load(open(os.path.join(CARDS, "cards.json"), encoding="utf8"))
    return _META

def char_mpp(ch, target_h):
    """world metres per card pixel so that the idle pose ink height equals target_h."""
    mt = meta(); idle = mt[ch + "_idle"]
    return target_h / max(1.0, float(idle["bbox"][3] - idle["bbox"][1]))

def add_card(pose_key, x, y, z, mpp, name=None, mat_tarjeta=None, cards_dir=None, collections=None, alpha_mode="STRAIGHT", em=0.32, tl=0.26, kd=0.86):
    """Creates a vertical textured quad; the card's feet anchor sits at (x, y, z). Returns the object."""
    if mat_tarjeta is None:
        from card_material import mat_tarjeta
    cards_dir = cards_dir or CARDS
    mt = meta(); key = pose_key if pose_key in mt else None
    if key is None: raise KeyError("card %s not in cards.json (have e.g. %s)" % (pose_key, list(mt)[:3]))
    info = mt[key]; wpx, hpx = info["w"], info["h"]
    png = os.path.join(cards_dir, "pc_" + key + ".png")
    if not os.path.exists(png): png = os.path.join(cards_dir, key + ".png")
    img = bpy.data.images.load(png, check_existing=True); img.alpha_mode = alpha_mode
    nm = name or ("p2d_" + key)
    me = bpy.data.meshes.new(nm); bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
    ax = 0.5 * wpx; ytop = (900.0 / 930.0) * hpx
    x0, x1 = -ax * mpp, ax * mpp
    z0, z1 = -(hpx - ytop) * mpp, ytop * mpp
    fc = bm.faces.new([bm.verts.new(v) for v in ((x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1))])
    for l, u in zip(fc.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = u
    bm.to_mesh(me); bm.free()
    m = mat_tarjeta(nm, img, em, tl, kd)
    me.materials.append(m)
    ob = bpy.data.objects.new(nm, me); (collections or bpy.context.scene.collection).objects.link(ob)
    ob.location = (x, y, z); ob["p2d"] = 1; ob["personaje"] = info.get("char", key); ob["pose"] = info.get("pose", "")
    return ob

def fcurves_of(idb):
    ad = getattr(idb, "animation_data", None)
    if not ad or not ad.action: return []
    act = ad.action
    try:
        out = []
        for layer in act.layers:
            for strip in layer.strips:
                for cb in strip.channelbags:
                    out += list(cb.fcurves)
        return out
    except Exception:
        return list(getattr(act, "fcurves", []))

def const_interp(idb, only=None):
    for fc in fcurves_of(idb):
        if only and only not in fc.data_path: continue
        for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

def swap_pose(planes, schedule):
    """planes: dict pose -> object for one character; schedule: list of (frame, pose). Keyframes hide_render (constant)."""
    poses = list(planes.keys())
    sched = sorted(schedule, key=lambda q: q[0])
    states = {p: [] for p in poses}
    cur = sched[0][1]; t0 = sched[0][0]
    for p in poses: states[p].append((t0, p == cur))
    for fr, p in sched[1:]:
        if p not in states: raise KeyError("%s not among %s" % (p, poses))
        for q in poses: states[q].append((fr, q == p))
    for p, st in states.items():
        ob = planes[p]
        for fr, vis in st:
            ob.hide_render = not vis; ob.hide_viewport = not vis
            ob.keyframe_insert("hide_render", frame=fr); ob.keyframe_insert("hide_viewport", frame=fr)
        const_interp(ob, "hide_")
    return planes

def add_character(ch, x, y, z, target_h, poses, schedule, c=None, cards_dir=None, mpp_override=None):
    """Adds one plane per pose of <ch> with the same feet anchor and schedules pose swaps.
    poses: list of pose names; schedule: [(frame, pose), ...] frames local to shot. Returns (planes, mpp)."""
    mpp = mpp_override or char_mpp(ch, target_h)
    planes = {}
    for p in poses:
        key = "%s_%s" % (ch, p)
        planes[p] = add_card(key, x, y, z, mpp, name="p2d_%s_%s" % (ch, p), cards_dir=cards_dir, collections=c, em=0.34, tl=0.24, kd=0.9)
        planes[p]["char"] = ch
    swap_pose(planes, schedule)
    return planes, mpp

def contact_shadow(sc, x, y, z=0.0, rx=0.34, ry=0.16, strength=0.85, c=None):
    """Soft elliptical contact shadow under feet."""
    m = bpy.data.materials.get("pg_contacto")
    if m is None:
        m = bpy.data.materials.new("pg_contacto"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
        N = nt.nodes.new; L = nt.links.new
        out = N("ShaderNodeOutputMaterial"); mx = N("ShaderNodeMixShader"); tr = N("ShaderNodeBsdfTransparent"); df = N("ShaderNodeBsdfDiffuse"); df.inputs["Color"].default_value = (0.025, 0.012, 0.02, 1)
        tc = N("ShaderNodeTexCoord"); mp = N("ShaderNodeMapping"); mp.inputs["Location"].default_value = (-1, -1, 0); mp.inputs["Scale"].default_value = (2, 2, 2)
        gr = N("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"; mul = N("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = strength; mul.use_clamp = True
        L(tc.outputs["UV"], mp.inputs[0]); L(mp.outputs[0], gr.inputs[0]); L(gr.outputs[0], mul.inputs[0]); L(mul.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(df.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, z + 0.006))
    ob = bpy.context.object; ob.name = "p2d_contacto"; ob.scale = (rx * 2, ry * 2, 1); ob.data.materials.append(m); ob.visible_shadow = False
    if c is not None: move_to(ob, c)
    return ob

# ---------------------------------------------------------------- cup piles / shelf products
CUP_COLS = ["#8A4A28", "#A85E32", "#C7773E", "#6E3A1E", "#B5683A", "#D08A4E"]
LID_COLS = ["#F2D27A", "#F6E2A2", "#E8B94E", "#FFF0C0"]
BOX_COLS = ["#E8B23A", "#D9633A", "#3E8A8E", "#E9DFC8", "#7A4A8C", "#4C8A4E", "#C43B32"]

def cup_mats():
    cups = [mat_paint("cup%d" % i, col, rough=0.5, noise=0.08, scale=18) for i, col in enumerate(CUP_COLS)]
    lids = [mat_paint("lid%d" % i, col, rough=0.35, noise=0.05, scale=10, metal=0.25) for i, col in enumerate(LID_COLS)]
    return cups, lids

def make_cup(name, loc, r=0.085, h=0.125, cups=None, lids=None, c=None, rotz=0.0):
    """A pudding cup: tapered brown cup + cream label band + foil lid, origin at base center."""
    cups = cups or [mat_paint("cup0", CUP_COLS[0])]; lids = lids or [mat_paint("lid0", LID_COLS[0])]
    import random as _r
    rnd = _r.Random(hash(name) & 0xffff)
    x, y, z = loc
    objs = []
    body = cyl(name, (x, y, z + h * 0.5), r * 0.82, h, cups[rnd.randrange(len(cups))], r2=None, verts=14, c=c)
    body.scale = (1.0, 1.0, 1.0)
    # tapered: cheap cone
    bpy.data.objects.remove(body, do_unlink=True)
    body = cyl(name, (x, y, z + h * 0.5), r * 0.8, h, cups[rnd.randrange(len(cups))], r2=r, verts=14, c=c)
    band = cyl(name + "_band", (x, y, z + h * 0.48), r * 0.93, h * 0.36, mat_paint("cupband", "#F2E2C0", rough=0.6, noise=0.05, scale=22), r2=r * 1.02, verts=14, c=c)
    lid = cyl(name + "_lid", (x, y, z + h * 0.99), r * 1.04, h * 0.08, lids[rnd.randrange(len(lids))], verts=16, c=c)
    for o in (body, band, lid): o.rotation_euler.z = rotz
    return [body, band, lid]

def pile_cone(prefix, cx, cy, base_r, top_z, y_span=0.8, c=None, seed=1, density=0.72, spacing=0.265, cup_r=0.112, cup_h=0.155, layer_h=0.163):
    """Huge heap of pudding cups and cartons; deterministic jitter. Cups fill a rounded cone against the back."""
    rnd = random.Random(seed); cups, lids = cup_mats(); objs = []
    boxmats = [mat_paint("pilebox%d" % i, col, rough=0.65, noise=0.08, scale=6) for i, col in enumerate(BOX_COLS)]
    band = mat_paint("cupband", "#F2E2C0", rough=0.6, noise=0.05, scale=22)
    layers = int(top_z / layer_h) + 1
    for iz in range(layers):
        z = 0.01 + iz * layer_h; t = z / max(0.01, top_z); rad = base_r * (1.0 - 0.80 * t ** 1.05)
        n = max(1, int(round(rad * 2.0 / spacing)))
        for iy in range(n):
            for ix in range(n):
                if rnd.random() > density: continue
                ox = (ix - (n - 1) / 2) * spacing + (rnd.random() - 0.5) * 0.07; oy = (iy - (n - 1) / 2) * spacing + (rnd.random() - 0.5) * 0.07
                if ox * ox + oy * oy > rad * rad: continue
                yy = cy + oy * (y_span / max(0.3, rad * 1.5))
                k = len(objs)
                if rnd.random() < 0.2 and rad > 0.38:
                    bm = boxmats[rnd.randrange(len(boxmats))]
                    b = box("%s_box%03d" % (prefix, k), (cx + ox, yy, z + 0.075), (0.3, 0.22, 0.18), bm, rot=(0, 0, (rnd.random() - 0.5) * 0.9), c=c)
                    objs.append(b)
                else:
                    cm = cups[rnd.randrange(len(cups))]; lm = lids[rnd.randrange(len(lids))]
                    cz = z; rz = rnd.random() * 3
                    body = cyl("%s_c%03d" % (prefix, k), (cx + ox, yy, cz + cup_h * 0.5), cup_r * 0.8, cup_h, cm, r2=cup_r, verts=12, c=c); body.rotation_euler.z = rz
                    bd = cyl("%s_b%03d" % (prefix, k), (cx + ox, yy, cz + cup_h * 0.48), cup_r * 0.93, cup_h * 0.36, band, r2=cup_r * 1.02, verts=12, c=c); bd.rotation_euler.z = rz
                    ld = cyl("%s_l%03d" % (prefix, k), (cx + ox, yy, cz + cup_h * 0.99), cup_r * 1.04, cup_h * 0.08, lm, verts=14, c=c); ld.rotation_euler.z = rz
                    objs += [body, bd, ld]
    return objs

# ---------------------------------------------------------------- world scene base
def fresh_scene(name, res=(1080, 1920), fps=30):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.name = name; sc.render.engine = "CYCLES"
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.resolution_percentage = 100; sc.render.fps = fps
    sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"; sc.render.film_transparent = False
    sc.view_settings.view_transform = "Khronos PBR Neutral"
    try: sc.view_settings.look = "None"
    except Exception: pass
    sc.view_settings.exposure = 0.0; sc.view_settings.gamma = 1.0
    return sc

def set_world(sc, col=(0.05, 0.06, 0.1), strength=0.6):
    w = bpy.data.worlds.new("world_" + sc.name); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes.get("Background"); bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = strength
    return w

def save_blend(path):
    os.makedirs(os.path.dirname(path), exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=path)
    print("SAVED", path, "objects:", len(bpy.data.objects))


# ---------------------------------------------------------------- heap of cups with layers
def heap_layers(prefix, cx, cy, base_r, top_z, c=None, seed=1, spacing=0.21, cup_r=0.105, cup_h=0.145, layer_h=0.132, density=0.86, y_span=0.95):
    """Big heap of pudding cups + cartons; returns list of layers, each a list of objects (cups in 3 pieces)."""
    rnd = random.Random(seed); cups, lids = cup_mats(); layers = []
    boxmats = [mat_paint("heapbox%d" % i, col, rough=0.66, noise=0.08, scale=6) for i, col in enumerate(BOX_COLS)]
    band = mat_paint("heapband", "#F2E2C0", rough=0.6, noise=0.05, scale=22)
    nl = int(top_z / layer_h) + 1
    for iz in range(nl):
        z = 0.01 + iz * layer_h; t = z / max(0.01, top_z); rad = base_r * (1.0 - 0.74 * t ** 1.1)
        n = max(1, int(round(rad * 2.0 / spacing)))
        objs = []
        for iy in range(n):
            for ix in range(n):
                if rnd.random() > density: continue
                ox = (ix - (n - 1) / 2) * spacing + (rnd.random() - 0.5) * 0.045
                oy = (iy - (n - 1) / 2) * spacing + (rnd.random() - 0.5) * 0.045
                if ox * ox + oy * oy > rad * rad: continue
                yy = cy + oy * (y_span / max(0.3, rad * 1.6))
                k = len(objs)
                if rnd.random() < 0.17 and rad > 0.3:
                    objs.append(box("%s_%d_%03d" % (prefix, iz, k), (cx + ox, yy, z + 0.07), (0.27, 0.2, 0.17), boxmats[rnd.randrange(len(boxmats))], rot=(0, 0, (rnd.random() - 0.5) * 0.8), c=c))
                else:
                    cm = cups[rnd.randrange(len(cups))]; lm = lids[rnd.randrange(len(lids))]; rz = rnd.random() * 3
                    objs.append(cyl("%s_%d_%03d" % (prefix, iz, k), (cx + ox, yy, z + cup_h * 0.5), cup_r * 0.8, cup_h, cm, r2=cup_r, verts=12, c=c))
                    objs.append(cyl("%s_%d_%03d_b" % (prefix, iz, k), (cx + ox, yy, z + cup_h * 0.48), cup_r * 0.93, cup_h * 0.36, band, r2=cup_r * 1.02, verts=12, c=c))
                    objs.append(cyl("%s_%d_%03d_l" % (prefix, iz, k), (cx + ox, yy, z + cup_h * 0.99), cup_r * 1.04, cup_h * 0.08, lm, verts=14, c=c))
        layers.append(objs)
    return layers

def show_from(objs, frame):
    """Objects hidden before <frame>, visible from <frame> (constant keys)."""
    if frame <= 0: return
    for ob in objs:
        ob.hide_render = True; ob.hide_viewport = True; ob.keyframe_insert("hide_render", frame=frame - 1)
        ob.hide_render = False; ob.hide_viewport = False; ob.keyframe_insert("hide_render", frame=frame)
        const_interp(ob, "hide_")

# ---------------------------------------------------------------- 3D text plates
def plate_text(name, body, loc, size, col_txt="#FFE9A8", col_bg="#3A1E1C", c=None, pad_x=0.12, pad_z=0.07, extrude=0.02, emit=0.45, rot_z=0.0, font=None):
    """A 3D sign: backing plate + extruded text, both facing -Y. Returns (plate, text)."""
    x, y, z = loc
    w = max(0.3, size * 0.62 * len(body) + 2 * pad_x); h = size * 1.18 + 2 * pad_z
    m_bg = mat_paint(name + "_bg", col_bg, rough=0.5, noise=0.04, scale=6, emit=0.10 if emit else 0, emit_col=col_bg)
    m_tx = mat_paint(name + "_tx", col_txt, rough=0.4, noise=0.02, scale=8, emit=emit, emit_col=col_txt)
    pl = box(name + "_pl", (x, y + 0.04, z), (w, 0.05, h), m_bg, bevel=0.02, c=c)
    tx = text(name + "_tx", body, (x, y, z - size * 0.02), size, m_tx, rot=(math.pi / 2, 0, 0), extrude=extrude, c=c, font=font)
    if rot_z:
        for o in (pl, tx):
            o.rotation_euler.rotate(Euler((0, 0, rot_z)))
    return pl, tx

def key_scale(objs, keys, base=None):
    """keys: [(frame, scale_factor)] applied to each object's base scale."""
    base = base or {o.name: tuple(o.scale) for o in objs}
    for o in objs:
        b = base[o.name]
        for fr, k in keys:
            o.scale = (b[0] * k, b[1] * k, b[2] * k); o.keyframe_insert("scale", frame=fr)
        for fc in fcurves_of(o):
            if "scale" in fc.data_path:
                for kp in fc.keyframe_points: kp.interpolation = "LINEAR"

def pop(objs, frame, dur=6, over=1.16, hide_before=True, hide_at=None):
    """Pop-in with overshoot then settle; optional hide at a later frame."""
    base = {o.name: tuple(o.scale) for o in objs}
    keys = []
    if hide_before:
        keys += [(max(0, frame - 1), 0.001), (frame, 0.12), (frame + 2, over), (frame + dur, 1.0)]
        for o in objs:
            o.hide_render = True; o.hide_viewport = True; o.keyframe_insert("hide_render", frame=max(0, frame - 1))
            o.hide_render = False; o.hide_viewport = False; o.keyframe_insert("hide_render", frame=frame)
            const_interp(o, "hide_")
    else:
        keys += [(frame, 0.12), (frame + 2, over), (frame + dur, 1.0)]
    if hide_at is not None:
        keys.append((hide_at, 1.0)); keys.append((hide_at + 1, 0.001))
        for o in objs:
            o.hide_render = False; o.keyframe_insert("hide_render", frame=hide_at)
            o.hide_render = True; o.keyframe_insert("hide_render", frame=hide_at + 1)
            const_interp(o, "hide_")
    key_scale(objs, keys, base)

def anim_group(objs, keys, rot_keys=None):
    """keys: [(frame, x, y, z, s)] absolute group origin + uniform scale; objects keep their offsets relative to the group origin at call time.
    Call BEFORE moving objects: origin0 = location of first object? We pass offsets explicitly: each obj's offset = (loc - group0) where group0 is given via key 'origin0'."""
    raise NotImplementedError

class Group:
    """Moving group: objs positioned relative to origin0; keys set the origin + scale per frame."""
    def __init__(self, objs):
        self.objs = objs
        self.off = {o.name: Vector(o.location) for o in objs}
        self.base_scale = {o.name: tuple(o.scale) for o in objs}
    def key(self, keys, hide=None, interp="BEZIER"):
        """keys: [(frame, x, y, z, s)] where (x,y,z) is the new origin0 position."""
        for o in self.objs:
            off = self.off[o.name]; bs = self.base_scale[o.name]
            for fr, x, y, z, sc in keys:
                o.location = (x + off.x, y + off.y, z + off.z); o.keyframe_insert("location", frame=fr)
                o.scale = (bs[0] * sc, bs[1] * sc, bs[2] * sc); o.keyframe_insert("scale", frame=fr)
            for fc in fcurves_of(o):
                for kp in fc.keyframe_points: kp.interpolation = interp
        if hide is not None:
            h0, h1 = hide
            for o in self.objs:
                o.hide_render = h0 > 0
                if h0 > 0:
                    o.hide_render = True; o.keyframe_insert("hide_render", frame=h0 - 1)
                    o.hide_render = False; o.keyframe_insert("hide_render", frame=h0)
                if h1 is not None:
                    o.hide_render = False; o.keyframe_insert("hide_render", frame=h1)
                    o.hide_render = True; o.keyframe_insert("hide_render", frame=h1 + 1)
                const_interp(o, "hide_")

def arc_keys(a, b, f0, f1, up=0.5, scale=1.0, fade=2):
    """Parabolic arc keys from a to b over frames f0..f1, then shrink to 0."""
    keys = []
    for f in range(f0, f1 + 1):
        u = (f - f0) / max(1.0, float(f1 - f0))
        keys.append((f, a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u + up * 4 * u * (1 - u), scale))
    keys.append((f1 + 1, b[0], b[1], b[2], scale)); keys.append((f1 + 1 + fade, b[0], b[1], b[2] - 0.02, 0.001))
    return keys

def face_cam(ob):
    """Rotate a text/plate object to face the camera (object's +Z normal toward -Y already when rot=(pi/2,0,0))."""
    return ob
