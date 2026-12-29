"""pack_fonts.py - embed every font into the set .blend files so renders anywhere show the same signs.
blender -b work/sets/set_market.blend -P pudding/pack_fonts.py
"""
import bpy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pghelp
for f in bpy.data.fonts:
    if f.filepath in ("<builtin>", ""): continue
    f.filepath = pghelp.FONT_B if pghelp.FONT_B else f.filepath
    try:
        f.pack()
        print("PACKED", f.name, len(f.packed_file.data) if f.packed_file else 0)
    except Exception as e:
        print("PACK FAIL", f.name, e)
bpy.ops.wm.save_mainfile()
print("SAVED_PACKED", bpy.data.filepath)
