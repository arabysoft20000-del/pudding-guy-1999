"""save_shot.py - build one shot on its set and save the assembled scene (for pass_through.py / inspection).
blender -b -P pudding/save_shot.py -- shot=S1 out=/tmp/opencode/S1.blend
"""
import bpy, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
P = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a)
import shots as S
sh = S.SHOT_BY_ID[P["shot"]]; out = P.get("out", "/tmp/opencode/%s.blend" % sh["id"])
bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE, "..", "work", "sets", "set_%s.blend" % sh["set"]))
sc = bpy.context.scene
S.build_shot(sc, sh)
bpy.ops.wm.save_as_mainfile(filepath=out)
print("SAVED_SHOT", out)
