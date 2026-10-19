"""Entry point. Run via build.sh, or: blender -b --python scripts/build.py -- --what all --out out"""
import sys, os, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from common import reset_scene, setup_world, setup_camera

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--what", default="all", choices=["all", "scenery", "figures", "items"])
ap.add_argument("--out", default="out")
ap.add_argument("--render", action="store_true")
a = ap.parse_args(argv)

reset_scene()
if a.what in ("all", "scenery"):
    import scenery; scenery.build()
if a.what in ("all", "figures"):
    import figures; figures.build()
if a.what in ("all", "items"):
    import items; items.build()
setup_world(); setup_camera()

os.makedirs(a.out, exist_ok=True)
base = os.path.join(a.out, a.what)
bpy.ops.wm.save_as_mainfile(filepath=base + ".blend")
bpy.ops.export_scene.gltf(filepath=base + ".glb")
if a.render:
    s = bpy.context.scene
    s.render.engine = "CYCLES"  # CPU path works headless (EEVEE needs a GPU/EGL)
    s.cycles.device, s.cycles.samples, s.cycles.use_denoising = "CPU", 32, False
    s.render.resolution_x, s.render.resolution_y = 1280, 720
    s.render.filepath = base + ".png"
    bpy.ops.render.render(write_still=True)
print("Saved", base)
