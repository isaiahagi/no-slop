"""Christmas light strings modelled + rendered in Blender (Cycles), transparent background.

Run:  blender -b --factory-startup -P lights_blender.py -- <key> <out_dir> [ss] [samples]
Outputs (in out_dir):  lights_<key>.png (RGBA beauty)  glow_<key>.png (emission pass, RGB)
Coordinates are image pixels (origin top-left); 1 px = 0.01 Blender units, camera is orthographic.
"""
import math
import os
import random
import sys
import time

import bpy
import bmesh
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:]
KEY, OUT = argv[0], argv[1]
SS = int(argv[2]) if len(argv) > 2 else 2
SAMPLES = int(argv[3]) if len(argv) > 3 else 64

K = 0.01  # blender units per image pixel

SIZES = {"1": (960, 540), "2": (1500, 500), "3": (2000, 1125)}
LAYOUT = {
    "1": dict(bulb=11, spacing=46, strings=[dict(anchors=[(-20, -2), (190, 6), (420, -4), (650, 8), (980, -2)], sag=[34, 40, 38, 34])]),
    "2": dict(bulb=11, spacing=48, strings=[dict(anchors=[(-20, 2), (260, 8), (560, -2), (900, 8), (1200, -2), (1520, 6)], sag=[34, 34, 34, 34, 34])]),
    "3": dict(bulb=20, spacing=92, strings=[dict(anchors=[(-30, -4), (400, 14), (820, -6), (1240, 14), (1640, -6), (2030, 8)], sag=[70, 76, 76, 76, 70])]),
}
W, H = SIZES[KEY]
cfg = LAYOUT[KEY]
b_px = cfg["bulb"]

COLORS = [
    ("red", (1.00, 0.05, 0.04)),
    ("yellow", (1.00, 0.62, 0.03)),
    ("green", (0.06, 0.85, 0.12)),
    ("orange", (1.00, 0.26, 0.02)),
    ("ice", (0.18, 0.62, 1.00)),
]

# --------------------------------------------------------------------------- scene
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6
sc.cycles.transparent_max_bounces = 8
sc.render.film_transparent = True
sc.render.resolution_x = W * SS
sc.render.resolution_y = H * SS
sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"
sc.render.image_settings.color_depth = "8"

# world: cool sky bounce so the dark parts of the plastic read blue like the art
world = bpy.data.worlds.new("W")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.30, 0.46, 0.90, 1.0)
bg.inputs["Strength"].default_value = 0.55
sc.world = world

# camera (orthographic, looking down -Z, +X right, +Y up)
cam_data = bpy.data.cameras.new("Cam")
cam_data.type = "ORTHO"
cam_data.ortho_scale = W * K
cam_data.clip_start = 0.1
cam_data.clip_end = 100
cam = bpy.data.objects.new("Cam", cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (W * K / 2, -H * K / 2, 20)
sc.camera = cam


def add_light(kind, loc, rot, energy, color, size=None):
    ld = bpy.data.lights.new(kind, kind)
    ld.energy = energy
    ld.color = color
    if size is not None and kind == "AREA":
        ld.size = size
    ob = bpy.data.objects.new(kind, ld)
    bpy.context.collection.objects.link(ob)
    ob.location = loc
    ob.rotation_euler = [math.radians(a) for a in rot]
    return ob


cx, cy = W * K / 2, -H * K / 2
# soft key from upper-left front, warm-white; gives the glossy highlight on glass + sockets
add_light("AREA", (cx - W * K * 0.25, 4.0, 9), (-20, -18, 0), 380 * (W * K / 9.6) ** 2, (1.0, 0.97, 0.92), size=5 * (W * K / 9.6))
# cool rim from the right
add_light("AREA", (cx + W * K * 0.35, 2.0, 7), (-30, 35, 0), 260 * (W * K / 9.6) ** 2, (0.7, 0.8, 1.0), size=4 * (W * K / 9.6))

# --------------------------------------------------------------------------- helpers
def catmull(points, sub=6):
    out = []
    n = len(points)
    for i in range(n - 1):
        p0 = points[max(i - 1, 0)]
        p1, p2 = points[i], points[i + 1]
        p3 = points[min(i + 2, n - 1)]
        for s in range(sub):
            t = s / sub
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[c]) + (-p0[c] + p2[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t2 + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t3) for c in range(2)))
    out.append(points[-1])
    return out


def revolve(name, profile, segs=48):
    """profile: list of (r, y). Revolve around the Y axis."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    verts = [bm.verts.new((r, y, 0)) for r, y in profile]
    for i in range(len(verts) - 1):
        bm.edges.new((verts[i], verts[i + 1]))
    bmesh.ops.spin(bm, geom=bm.verts[:] + bm.edges[:], cent=(0, 0, 0), axis=(0, 1, 0), angle=math.tau, steps=segs, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    return me


def link(obj):
    bpy.context.collection.objects.link(obj)
    return obj


def principled(name, base, rough, metallic=0.0, coat=0.0, spec=0.5):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*base, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metallic
    p.inputs["Coat Weight"].default_value = coat
    p.inputs["Specular IOR Level"].default_value = spec
    return m


def bulb_material(name, col):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    p = nt.nodes.new("ShaderNodeBsdfPrincipled")
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.30
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.02
    ramp.color_ramp.elements[1].position = 0.34
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    hot = tuple(min(1.0, c * 0.50 + 0.50) for c in col)           # lighter, warm hot core
    mix.inputs[6].default_value = (*hot, 1)                         # RGBA "A": centre
    mix.inputs[7].default_value = (*col, 1)                         # RGBA "B": rim (saturated)
    p.inputs["Base Color"].default_value = (*[c * 0.22 for c in col], 1)
    p.inputs["Roughness"].default_value = 0.10
    p.inputs["Coat Weight"].default_value = 0.55
    p.inputs["Coat Roughness"].default_value = 0.04
    p.inputs["Specular IOR Level"].default_value = 0.9
    p.inputs["Emission Strength"].default_value = 1.9
    nt.links.new(lw.outputs["Facing"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], mix.inputs[0])
    nt.links.new(mix.outputs[2], p.inputs["Emission Color"])        # RGBA result
    nt.links.new(p.outputs["BSDF"], out.inputs["Surface"])
    return m


# --------------------------------------------------------------------------- geometry (unit = 1 bulb radius-ish)
bulb_profile = catmull([
    (0.34, 0.02), (0.42, -0.10), (0.66, -0.36), (0.88, -0.74), (0.95, -1.14),
    (0.87, -1.54), (0.64, -1.90), (0.32, -2.14), (0.0, -2.22),
], sub=7)
bulb_mesh_proto = revolve("BulbMesh", bulb_profile, segs=56)

socket_profile = [
    (0.0, 1.00), (0.46, 1.00), (0.54, 0.97), (0.58, 0.90), (0.60, 0.70), (0.60, 0.50),
    (0.70, 0.46), (0.72, 0.40), (0.72, 0.30), (0.62, 0.26), (0.62, 0.20), (0.72, 0.16),
    (0.72, 0.08), (0.62, 0.04), (0.50, 0.02), (0.38, 0.02),
]
socket_mesh = revolve("SocketMesh", socket_profile, segs=40)

mat_socket = principled("Socket", (0.012, 0.16, 0.055), 0.32, coat=0.25, spec=0.6)
mat_wire = principled("Wire", (0.010, 0.085, 0.035), 0.42, coat=0.15, spec=0.5)
mat_metal = principled("Hook", (0.55, 0.58, 0.64), 0.32, metallic=1.0)
socket_mesh.materials.append(mat_socket)

bulb_meshes = {}
for name, col in COLORS:
    me = bulb_mesh_proto.copy()
    me.materials.append(bulb_material("Bulb_" + name, col))
    bulb_meshes[name] = me

# wire clip block that the cable runs through (a bit chunkier than the cable)
clip_me = bpy.data.meshes.new("ClipMesh")
bm = bmesh.new()
bmesh.ops.create_cube(bm, size=1.0)
bmesh.ops.scale(bm, vec=(1.55, 0.55, 0.70), verts=bm.verts)
bm.to_mesh(clip_me)
bm.free()
clip_me.materials.append(mat_socket)

# --------------------------------------------------------------------------- string paths
def lerp(a, b, t):
    return a + (b - a) * t


def swag_points(p0, p1, sag, n=600):
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append((lerp(p0[0], p1[0], t), lerp(p0[1], p1[1], t) + sag * 4 * t * (1 - t)))
    return pts


def resample(pts, spacing, offset=0.5):
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    total = sum(seg)
    count = max(1, int(round(total / spacing)))
    step = total / count
    out, target, acc, j = [], step * offset, 0.0, 0
    while target < total and j < len(seg):
        while acc + seg[j] < target and j < len(seg) - 1:
            acc += seg[j]
            j += 1
        f = (target - acc) / max(1e-9, seg[j])
        x = lerp(pts[j][0], pts[j + 1][0], f)
        y = lerp(pts[j][1], pts[j + 1][1], f)
        ang = math.atan2(-(pts[j + 1][1] - pts[j][1]), pts[j + 1][0] - pts[j][0])  # world angle (y up)
        out.append((x, y, ang))
        target += step
    return out


def px(x, y, z=0.0):
    return Vector((x * K, -y * K, z))


rnd = random.Random(11)
idx = 0
wire_r = b_px * 0.15 * K

for st in cfg["strings"]:
    anchors = st["anchors"]
    for i in range(len(anchors) - 1):
        pts = swag_points(anchors[i], anchors[i + 1], st["sag"][i])
        # cable
        cd = bpy.data.curves.new(f"Wire{idx}_{i}", "CURVE")
        cd.dimensions = "3D"
        cd.bevel_depth = wire_r
        cd.bevel_resolution = 4
        cd.resolution_u = 2
        spl = cd.splines.new("POLY")
        sub = pts[::6]
        if sub[-1] != pts[-1]:
            sub.append(pts[-1])
        spl.points.add(len(sub) - 1)
        for pt, (x, y) in zip(spl.points, sub):
            v = px(x, y, 0)
            pt.co = (v.x, v.y, v.z, 1)
        cd.materials.append(mat_wire)
        link(bpy.data.objects.new(f"Wire{idx}_{i}", cd))

        # bulbs
        for (x, y, ang) in resample(pts, cfg["spacing"]):
            name, col = COLORS[idx % len(COLORS)]
            idx += 1
            slope_deg = math.degrees(ang)
            tilt = slope_deg * 0.25 + rnd.uniform(-7, 7)          # degrees, ccw positive in world
            s = b_px * K
            z = rnd.uniform(-0.01, 0.01)
            twist = math.radians(rnd.uniform(-10, 10))
            base = (Matrix.Translation(px(x, y, z))
                    @ Matrix.Rotation(math.radians(tilt), 4, "Z")
                    @ Matrix.Rotation(twist, 4, "X")
                    @ Matrix.Scale(s, 4)
                    @ Matrix.Translation((0, -0.62, 0)))
            ob = link(bpy.data.objects.new(f"Bulb{idx}", bulb_meshes[name]))
            ob.matrix_world = base
            so = link(bpy.data.objects.new(f"Socket{idx}", socket_mesh))
            so.matrix_world = base
            # wire clip aligned with the wire direction
            clip = link(bpy.data.objects.new(f"Clip{idx}", clip_me))
            clip.matrix_world = (Matrix.Translation(px(x, y, z))
                                 @ Matrix.Rotation(ang, 4, "Z")
                                 @ Matrix.Scale(s, 4))
    # hooks where the string is anchored on screen
    for (ax, ay) in anchors:
        if 0 <= ax <= W and -4 <= ay <= H:
            m = bpy.data.meshes.new("HookMesh")
            bm = bmesh.new()
            bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=14, radius=b_px * 0.42 * K)
            bm.to_mesh(m)
            bm.free()
            for p in m.polygons:
                p.use_smooth = True
            m.materials.append(mat_metal)
            h = link(bpy.data.objects.new("Hook", m))
            h.location = px(ax, ay, 0.01)
            h.scale = (1, 1, 0.55)

# --------------------------------------------------------------------------- compositor: beauty + emission pass
vl = sc.view_layers[0]
vl.use_pass_emit = True
sc.use_nodes = True
nt = sc.node_tree
nt.nodes.clear()
rl = nt.nodes.new("CompositorNodeRLayers")
comp = nt.nodes.new("CompositorNodeComposite")
nt.links.new(rl.outputs["Image"], comp.inputs["Image"])
fo = nt.nodes.new("CompositorNodeOutputFile")
fo.base_path = OUT
fo.format.file_format = "PNG"
fo.format.color_mode = "RGB"
fo.format.color_depth = "8"
fo.file_slots[0].path = f"glow_{KEY}_"
nt.links.new(rl.outputs["Emit"], fo.inputs[0])

os.makedirs(OUT, exist_ok=True)
if os.environ.get("SAVE_BLEND"):
    bpy.ops.wm.save_as_mainfile(filepath=os.environ["SAVE_BLEND"])
    print("SAVED_BLEND", os.environ["SAVE_BLEND"])
if os.environ.get("NO_RENDER"):
    sys.exit(0)
sc.render.filepath = os.path.join(OUT, f"lights_{KEY}.png")
t0 = time.time()
bpy.ops.render.render(write_still=True)
print(f"RENDER_DONE key={KEY} size={W*SS}x{H*SS} samples={SAMPLES} t={time.time()-t0:.1f}s objects={len(bpy.data.objects)}")
