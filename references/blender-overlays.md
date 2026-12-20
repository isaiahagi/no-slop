# Blender and 3D renders, including overlays composited onto 2D art

Contents: why 3D, the headless recipe, modeling, materials, lighting, rendering, compositing back, gotchas, 3D slop tells.

## Why reach for Blender

When an element has real structure, a modeled and rendered version looks more crafted than a drawn approximation, because the shading, occlusion, reflections and edges all come out of geometry that actually exists. The user said procedural lights "looked too AI"; modeled lights (cable, sockets, glass bulbs) fixed that. Use the same approach for ropes, signs, ornaments, chains, logos in 3D, props.

## Running Blender

- The user's open Blender can be driven through the Blender MCP. If it can't connect (Blender closed, addon outdated), do not modify the user's addon just to get through. Run Blender headless instead:

  ```
  "C:\Program Files\Blender Foundation\Blender 4.4\blender.exe" -b --factory-startup -P script.py -- arg1 arg2
  ```
  Find the install with a search for `blender.exe`; the registry uninstall entry lists `InstallLocation`.
- Read script args with `sys.argv[sys.argv.index("--") + 1:]`.
- Start from `bpy.ops.wm.read_factory_settings(use_empty=True)` so nothing from a default scene leaks in.
- Run long renders in the background and wait for the completion notification instead of polling.
- Save a `.blend` next to the output so the user can tweak and re-render. A script flag to save without rendering is cheap to add.

## Matching a 2D image exactly

- Use an **orthographic camera** looking down -Z with `ortho_scale = image_width * units_per_pixel`, positioned at the image center. Pick one scale (for example 0.01 BU per pixel) and place everything in image pixel coordinates (flip Y). Then positions in the render line up 1:1 with positions in the source image.
- Set the render resolution to 2x the image and downscale when compositing.
- `film_transparent = True`, PNG RGBA, 8-bit is enough.
- `view_transform = "Standard"`, `look = "None"`. Filmic or AgX will shift the colors away from the flat art around them.

## Modeling objects that read as real

- **Surfaces of revolution** (bulbs, sockets, beads, bells): build a profile as (radius, y) points, optionally smooth it with Catmull-Rom, then `bmesh.ops.spin`. Add ridges, a collar, a neck. Shade smooth.
- **Cables and strings**: a POLY or Bezier curve with `bevel_depth`, following the same catenary or parabola you'd use in 2D. Give wires a thickness that suits the scale (about 0.15 of a bulb radius for light strings).
- **Details that sell it**: sockets with rings, a clip where the wire passes through, hooks or nails at anchors, a slight random twist toward and away from the camera, a few hundredths of Z jitter.
- **Variation with causes**: bulbs hang along gravity with a small tilt from the local wire slope plus a few degrees of jitter. Spacing is even along arc length but not mathematically perfect.
- Instance geometry (shared mesh data, per-object transforms) when repeating; it keeps files small and renders fast.

## Materials

- Emissive glass that doesn't wash out: Principled BSDF with a low base color (about 0.2 x the bulb color), roughness about 0.1, coat about 0.5, and emission strength around 1.5 to 2. Higher strength bleaches colors to pastel; that's the most common failure.
- Add a "hot core": mix a lighter version of the color at the center into the saturated rim using Layer Weight (Facing) -> Color Ramp -> Mix. Keep the hot region small (ramp positions about 0.02 to 0.35) or the whole bulb goes white.
- Wire and sockets: dark plastic or rubber, slightly different greens or grays, a little coat so the key light catches them.
- Metals only where metal exists (hooks, caps), with roughness around 0.3.

## Lighting for overlays

- A soft area light from upper-left front for highlights, a cooler weaker rim from the right, and a low-strength bluish world color so shadowed parts pick up the sky tone of the art underneath.
- Keep the key light modest. A strong key turns glossy coats and base colors chalky and pastel.
- Match the light direction of the source art if it has one.

## Getting the glow

- Enable the **Emission pass** (`view_layer.use_pass_emit = True`) and write it with a File Output node (`file_slots[0].path`; the file gets a frame suffix like `_0001`). Use it to build per-bulb bloom in post: blur tightly for the core halo, blur wide and faintly for bloom, then **screen**-blend onto the base image. Don't draw one global haze.
- The beauty render stays a clean transparent PNG; compose it with premultiplied-alpha resizing.

## Compositing back (Pillow)

```python
lights = Image.open("lights.png").convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")  # premultiplied resize
glow   = Image.open("glow_0001.png").convert("RGB").resize(size, Image.LANCZOS)
halo   = ImageChops.add(glow.filter(GaussianBlur(b*0.7)).point(lambda v: int(v*.75)),
                        glow.filter(GaussianBlur(b*2.4)).point(lambda v: int(v*.55)))
img = screen(img, halo)                       # light
img = Image.alpha_composite(img.convert("RGBA"), lights).convert("RGB")  # objects
```

## Gotchas (all hit in real runs)

- **Mix node sockets**: in Blender 4.x `ShaderNodeMix` has float, vector and color variants. `inputs["A"]` returns the float one. For RGBA use `inputs[6]` (A) and `inputs[7]` (B), factor `inputs[0]`, and the color output is `outputs[2]`. Getting this wrong silently gives gray emission and blown-out white bulbs.
- **Layer Weight Facing** is 0 at the center of a surface facing the camera and rises to 1 at the silhouette.
- **Principled input names** (4.x): `Coat Weight`, `Coat Roughness`, `Specular IOR Level`, `Emission Color`, `Emission Strength`.
- **Compositor in 4.4** uses `scene.use_nodes = True` and `file_slots`. Blender 5.x changes the File Output node API; check the version first.
- **Transparent glass** over a transparent world renders see-through at the alpha level. For colored bulbs, use a glossy emissive shell rather than true transmission.
- Smooth shading across hard corners looks wrong; either add soft transition points in the profile or smooth by angle.
- Render time for light strings is small (seconds at 1920x1080, about a minute at 4000x2250 with 128 samples on CPU).

## 3D slop tells

- Default gray or plastic materials, no variation in roughness.
- Perfect symmetry, perfect bevels of identical width everywhere.
- Floating objects without contact shadows or support.
- Everything lit by one studio-style HDRI regardless of the scene it will sit in.
- Bloom pushed so far that edges disappear.
- Scale mistakes: a bulb the size of a basketball, a cable as thick as a rope.
- Textures with visible tiling.

`assets/lights_blender.py` is a complete working example: parametric light strings (cable, sockets, clips, five bulb colors), orthographic pixel-space camera, emission pass, transparent output, optional `.blend` save. Adapt the layout dict and the camera mapping rather than rewriting it.
