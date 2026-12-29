"""render_chunk.py - render global frames of Pudding Guy 1999 from the set blends + shot builders.

blender -b -P pudding/render_chunk.py -- range=1-24 res=540x960 spp=12 out=/tmp/opencode/out [shots=S1,S2] [blend_dir=work/sets] [skip_existing=1]
Output files are named by GLOBAL frame: out/f_00001.png ...
"""
import bpy, sys, os, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
P = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a) if "--" in sys.argv else {}

rng = P.get("range", "1-1")
if "-" in rng:
    a, b = [int(v) for v in rng.split("-")]; PICK = None
else:
    PICK = set(int(v) for v in rng.split(",") if v); a, b = min(PICK), max(PICK)
w, h = [int(v) for v in P.get("res", "540x960").split("x")]
spp = int(P.get("spp", 12)); out = P.get("out", "/tmp/opencode/out")
only = [s for s in P.get("shots", "").split(",") if s]
sets_dir = P.get("blend_dir", os.path.join(os.path.dirname(HERE), "work", "sets"))
skip = int(P.get("skip_existing", "0")); step = int(P.get("step", "1"))
os.makedirs(out, exist_ok=True)

import pghelp
from pghelp import fcurves_of
import shots as S

def setup_render(sc):
    sc.render.resolution_x = w; sc.render.resolution_y = h; sc.render.resolution_percentage = 100
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = spp
    sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.05
    try:
        sc.cycles.use_denoising = True; sc.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass
    sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2; sc.cycles.transmission_bounces = 1
    sc.render.threads_mode = "AUTO"; sc.render.use_persistent_data = True
    sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"; sc.render.image_settings.compression = 30
    sc.render.fps = 30

t_all = time.time(); n_done = 0
for sh in S.SHOTS:
    if sh["f1"] < a or sh["f0"] > b: continue
    if only and sh["id"] not in only: continue
    lo = max(a, sh["f0"]); hi = min(b, sh["f1"])
    todo = [f for f in range(lo, hi + 1) if (PICK is None or f in PICK) and (f - lo) % step == 0 and not (skip and os.path.exists(os.path.join(out, "f_%05d.png" % f)))]
    if not todo: continue
    bpy.ops.wm.open_mainfile(filepath=os.path.join(sets_dir, "set_%s.blend" % sh["set"]))
    sc = bpy.context.scene
    t0 = time.time()
    n = S.build_shot(sc, sh)
    setup_render(sc)
    print("BUILT", sh["id"], "objects", len(sc.objects), "in %.1fs" % (time.time() - t0), flush=True)
    for f in todo:
        sc.frame_set(f - sh["f0"])
        sc.render.filepath = os.path.join(out, "f_%05d.png" % f)
        t1 = time.time()
        bpy.ops.render.render(write_still=True)
        n_done += 1
        print("FRAME", sh["id"], f, "%.1fs" % (time.time() - t1), flush=True)
print("DONE frames=%d total=%.1fs" % (n_done, time.time() - t_all), flush=True)
