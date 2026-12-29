"""look.py - quick look at a set. blender -b -P look.py -- set=market out=/tmp/x.png cam=0,-6.2,1.35 tgt=0,0.6,1.35 lens=40 w=540 h=960 spp=16"""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pghelp import *

P = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a) if "--" in sys.argv else {}
s = P.get("set", "market"); out = P.get("out", "/tmp/opencode/look_%s.png" % s)
cam = tuple(float(v) for v in P.get("cam", "0,-6.2,1.35").split(","))
tgt = tuple(float(v) for v in P.get("tgt", "0,0.6,1.35").split(","))
lens = float(P.get("lens", 40)); w = int(P.get("w", 540)); h = int(P.get("h", 960)); spp = int(P.get("spp", 16))
bpy.ops.wm.open_mainfile(filepath=os.path.join(SETS, "set_%s.blend" % s))
sc = bpy.context.scene
c = make_camera("cam", cam, tgt, lens)
sc.camera = c
sc.render.resolution_x = w; sc.render.resolution_y = h; sc.render.resolution_percentage = 100
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = spp
sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.05
try:
    sc.cycles.use_denoising = True; sc.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception: pass
sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2; sc.cycles.transmission_bounces = 1
sc.render.threads_mode = "AUTO"
sc.render.filepath = out
sc.render.image_settings.file_format = "PNG"
bpy.ops.render.render(write_still=True)
print("LOOK", out)
