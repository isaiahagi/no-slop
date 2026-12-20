# no-slop


# no-slop

Slop is what you get when every decision was the default one. The gradient is the one everybody's gradient is, the glow is on everything, the card has the same rounded corners and soft shadow as ten thousand other cards, the sentence could be pasted into any product's announcement. People spot it in under a second, usually without being able to say why, and once they have spotted it they stop giving the work any credit.

This skill is about quality, not disguise. The goal is work with real decisions in it. If anyone asks how something was made, answer honestly.

## What actually causes slop

Two things, and they need different fixes.

1. **Generic.** The most statistically likely option got picked: the default font, the default palette, the default layout, the default phrasing. Fix: make a specific decision, anchored to something real (the user's art, the product, the audience, a physical reference).
2. **Decoration standing in for craft.** Glow, sparkles, gradients, bevels, shadows, comments, abstractions and "polish" passes that add visual noise because the real work (modeling the object, writing the sentence, designing the state) was skipped. Fix: do the real work, then remove effects until each remaining one has a reason.

A good test for any element: *what would the lazy version of this be, and how is mine different on purpose?* If you can't answer, it's the lazy version.

## Workflow

### 1. Collect the real references
- The user's own material is the reference: images they pasted, assets they named, their existing logo, copy they wrote. Study it before inventing anything. Sample actual colors, measure outline weights, note the line quality, the type, the grain, the spacing, the voice.
- Do not borrow style from other files in the project unless the user pointed at them. If the user rejects something ("those are ass, don't use those"), drop it for the rest of the task and don't quietly reuse it later.
- Match the work you are adding to. New elements should look like they were made by the same hand as the old ones, not dropped on top.

### 2. Name the tells before you build
Write down the 3 to 5 most likely defaults for this kind of task (the domain files below list them) and decide for each one: avoid it, or keep it on purpose. Doing this first matters because tells are much harder to see once you have built the thing and fallen into it.

### 3. Build the real thing
When the object has real structure, model that structure instead of approximating its look. Christmas lights drawn as ellipses with gradients read as fake. The same lights modeled with a cable, ridged sockets and glass bulbs, then rendered, read as an object. The same applies to a UI built from real design tokens versus one assembled from library defaults, and to copy built from actual changes versus adjectives.

If the real route is available (Blender is installed, the project has its tokens, the changelog exists), prefer it. Say so briefly if you chose it and why.

### 4. Add restraint
- One focal point per composition. One effect per element. A hierarchy someone can read at thumbnail size.
- Remove the last 20%. Take each effect off one at a time; if nobody would miss it, it was slop.
- Effects need a cause. Light comes from emitters and falls off with distance. Shadows sit under things. Motion has a reason. Color has a job.

### 5. Look at it, at two scales
Render or screenshot the result, then actually look at it: once at thumbnail size (does the hierarchy hold?) and once at 100% or zoomed (edges, fringes, alignment, seams, text rendering). Read the copy aloud. Run the tells audit below and fix what you find. Two or three passes beats one big one.

### 6. Report honestly
Say what you changed, what you checked, and what is still generic or procedural. Don't claim it no longer looks AI-made; say which tells you removed and which suspects remain.

## Tells audit (all domains)

Run through this before delivering. Each "yes" is something to fix or justify.

- Is any effect applied to everything equally (same glow, same shadow, same radius, same gradient)?
- Does a default stand in for a decision (stock font, stock gradient, stock icon, stock phrasing)?
- Is anything perfectly symmetric, perfectly evenly spaced, or perfectly identical where the real thing would vary a little?
- Are there decorative extras nobody asked for (sparkles, particles, badges, emoji, "new" pills, confetti)?
- Is there a glow or haze that tints a large area rather than coming from a visible source?
- Does the color scheme come from the product or from a generic "modern" palette?
- Would this sentence, layout or component fit unchanged into a different product?
- Is polish being faked with more layers instead of better structure?
- Has everything been given the same level of detail, so there is nothing to look at first?
- Do the new parts match the existing parts' outline weight, grain, lighting direction and voice?

## Domain references

Read the file that fits the task. Read more than one if the work crosses domains (a banner with copy, a UI with illustrations).

| Work | Read |
|---|---|
| Images, thumbnails, banners, logos, title text, key art, compositing | `references/visual-art.md` |
| Anything modeled or rendered in Blender, or overlays composited from 3D | `references/blender-overlays.md` (working example in `assets/lights_blender.py`) |
| Web pages, app UI, dashboards, Roblox/game UI, HUDs | `references/ui-and-web.md` |
| Code, commits, READMEs, PR text | `references/code.md` |
| Copy, announcements, patch notes, descriptions, replies | `references/writing.md` |

## When the user says "it still looks AI"

They are reacting to something specific that you can't see from the inside. Don't defend the work and don't ask them to explain taste they may not be able to articulate.

1. List the suspects in order of how much of the frame they cover and how procedural they are. The biggest and most procedural element is the likeliest cause, not the one you touched last.
2. Fix the top suspect for real (usually by building it properly, not by tweaking parameters), then name the next suspect and offer to fix it too. Today's example: after the lights were redrawn in Blender, the glossy gradient title was the obvious next suspect.
3. Ask a question only when two fixes would conflict, and make it a pointed one with a recommended answer.

## Don't overcorrect

Anti-slop can become its own slop. Fake imperfection (random noise, distress textures on everything, hand-drawn fonts, all-lowercase copy, deliberately crooked layouts) is just a different default. Imperfection earns its place only when it has a cause: gravity makes bulbs hang unevenly, a sticker sits slightly off because someone slapped it on, a real person would write the casual line in a Discord post. When in doubt, be cleaner and more specific, not messier.



---

# Reference: blender-overlays.md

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



---

# Reference: code.md

# Code, commits, READMEs

Contents: tells, fixes, repo and game-dev specifics, checks.

Code slop is code that looks written without having read the codebase: it works on the happy path, duplicates things that exist, and carries ceremony nobody asked for. Reviewers feel it as extra reading with no extra value.

## The tells

- **Comments that restate the code** (`// loop through players`), banner comments, a docstring on every trivial function, section dividers.
- **Defensive code for situations that can't happen**: null checks on values the type system or a caller already guarantees, `try/except` that swallows everything and prints, fallbacks that hide real failures.
- **Abstraction with one user**: a `Manager`, `Handler`, `Factory` or `Service` wrapping three lines; interfaces with one implementation; config for values that never change.
- **Generic naming**: `data`, `result`, `item`, `temp`, `utils`, `helper`, `process()`, `handle()`. Names that don't say what domain thing they are.
- **Parallel systems**: a new remote, module, or util that duplicates one already in the project because the existing one wasn't found.
- **Leftovers**: TODOs and stubs shipped as if done, `print` debugging, unused imports and parameters, dead branches, commented-out code, emojis in logs.
- **Placeholders presented as real**: fake data, hardcoded IDs and URLs, "example" values in production paths.
- **Drive-by rewrites**: reformatting and renaming unrelated code, "cleaning up" something that worked, changing public behavior in a bugfix.
- **Backwards-compatibility shims** for code that was never released.
- **README and PR text slop**: emoji headings, "Features" lists of the obvious, a table of contents on a 30-line file, claims of being "production-ready" without evidence.
- **Tests that assert nothing** or only mirror the implementation.

## Fixes

- **Read the neighbors first.** Match the repo's structure, naming, error handling, module boundaries and style. Search for an existing function, remote, module or constant before adding one.
- **Smallest change that solves the problem.** Touch only what the task needs. If something adjacent is wrong, mention it instead of silently rewriting it.
- **Names from the domain.** `possessionTeam`, `reboundWindow`, `ShotRequest`, not `data2` or `handleStuff`.
- **Comments say why**: the constraint, the surprising behavior, the bug a line prevents. If a comment says what, rename or restructure instead.
- **Errors**: handle what can be recovered from, surface what can't, and keep the error informative. Don't catch to silence.
- **Delete more than you add** when possible. Unused code is a liability.
- **Make behavior testable and test behavior**: inputs, outputs, edge cases, the failure that motivated the change.
- **Commit and PR text**: what changed and why in plain words, one logical change per commit, no hype.

## Roblox and Luau specifics (the user's standards)

- Keep rewards, purchases and progression server-authoritative; validate every client request on the server (types, ranges, cooldowns, ownership).
- Reuse existing remotes and modules before creating new ones; avoid duplicate systems.
- No `while true do` loops that could be events; disconnect connections and clean up instances to avoid leaks.
- Handle DataStore failures and rate limits (retry with backoff, don't overwrite on failed load).
- Strict typing where it helps; readable, modular Luau.
- Don't say it works because it compiles. Test in Studio, read Output, and report what was and wasn't tested.

## Checks before delivering

1. Read your own diff as a reviewer. Every added line should have a reason.
2. Search for duplicates of anything new you added.
3. Remove debug output, dead code and comments that restate code.
4. Run the project's tests, linter and typechecker if they exist, and say so (or say you couldn't).
5. Describe limitations and risks honestly in the summary.



---

# Reference: ui-and-web.md

# UI and web: pages, apps, dashboards, game and Roblox UI

Contents: tells, fixes, type and color, motion, states, game and Roblox UI, checks.

## The tells (the "vibecoded" look)

- **The default gradient.** Purple to blue or indigo to pink backgrounds, gradient text on the headline, animated gradient blobs behind the hero.
- **Glassmorphism everywhere.** Blurred translucent cards over a colorful backdrop, with a 1px white border at 10% opacity.
- **One component, repeated.** `rounded-2xl`, soft `shadow-lg`, same padding, same border, on every card, button, input and modal.
- **The template page.** Hero with a big claim and two buttons, a row of three feature cards with icons in tinted squares, a testimonial strip, a pricing grid, a CTA band. Centered text throughout.
- **Stock typography.** One sans (usually Inter or the system font) at a few default sizes, no hierarchy beyond bold versus not bold.
- **Decorative icons.** Emoji as feature icons, or a mixed bag of icon styles and stroke weights.
- **Fake substance.** Invented testimonials, "10k+ happy users", logos of companies that don't use it, lorem-ish feature descriptions, stock avatars.
- **Neon on dark.** Dark mode with glowing borders and colored shadows on everything.
- **Hover scale and fade-in on scroll for every element.** Motion applied as seasoning.
- **Low-contrast gray body text, pure black and pure white, and a 4px-gray border on everything.**
- **Missing states.** Only the happy path is designed: no empty, loading, error, disabled, focus or pressed states.

## Fixes

- **Start from a point of view.** Write three adjectives for the product and one thing it must not feel like. A basketball game and a banking app should not share a layout.
- **Derive the palette from the product.** Sample the logo, key art or in-game colors. One dominant neutral family, one accent used sparingly (about 5 to 10% of the surface), one semantic set (success, warning, error). Off-black and off-white with a hint of the brand hue beat #000 and #fff.
- **Hierarchy with real contrast.** A clear scale (for example 1.25 to 1.5 ratio between steps), a deliberate weight for each level, tighter tracking on large display text, looser on small caps. Choose a typeface that fits the product, pair it with a plain workhorse, and use them consistently.
- **Vary density to match content.** Dense where the user scans (tables, inventories, leaderboards), airy where they decide (the primary action). Align left by default and center only when the content is a single focal message.
- **Spacing as rhythm.** Tight inside groups, generous between groups. Same-looking gaps everywhere is the tell.
- **One icon language.** One set, one stroke weight and corner style, sized on a grid. Or draw them. Never mix with emoji.
- **Real content.** Use the real changelog, real item names, real numbers, real screenshots. If content is missing, leave an honest placeholder and tell the user, don't invent testimonials or stats.
- **Constrain the border radius and shadow to a small set** of tokens (for example two radii, two elevations) and use them by meaning, not by default.

## Motion

- One signature motion that fits the product, used consistently, instead of motion everywhere.
- Durations about 120 to 250 ms for UI feedback, up to 400 ms for large transitions. Ease-out for entering, ease-in for leaving, springs only where the physical metaphor fits.
- Animate meaning: the thing that changed, the thing that was pressed. Don't animate decoration.
- Respect reduced-motion preferences on web.

## States and edge cases

For each interactive element list and design: default, hover, focus-visible, pressed, disabled, loading, error. For each screen: empty, loading, partial, error, overflow (long names, big numbers, many items). Check small and large viewport sizes and text scaling. A page that is only good with perfect data is slop.

## Game UI and Roblox

Follow the user's standards: original and consistent visuals, desktop, mobile and gamepad support, safe areas, restrained animation, no generic AI-looking interface patterns.

Tells in Roblox UI:
- Default fonts (Gotham, SourceSans) in white, thin white `UIStroke`, `UICorner` of 8 on dark gray frames.
- Every panel slides in with the same tween; every button is the same blue.
- Emoji or random free-model icons in one panel, flat icons in another.
- No pressed, hover or disabled states; no feedback sounds; no selection state for gamepad.
- `TextScaled` everywhere with no size constraints, so text sizes vary by panel.
- Panels sized in offset pixels so they break on phones.

Fixes:
- Define **design tokens in one module** (colors, radii, stroke widths and colors, fonts, padding, shadow, tween times) and build all panels from it. Change the look once, not forty times.
- Give panels character from the game's own art: the court, the jerseys, the logo's outline color and shape language, a hand-made 9-slice for frames and buttons.
- Consistent button feedback (idle, hover, press, disabled) with a small scale and color response, a click sound, and a clear gamepad selection highlight.
- Layout with scale plus `UIAspectRatioConstraint`, `UISizeConstraint` and safe-area insets. Check at least a phone portrait and landscape size, a tablet, and a 16:9 desktop.
- Text with `UITextSizeConstraint`, an intentional outline or shadow, and a type hierarchy (title, label, value, caption).
- Keep clutter off the HUD during play. One thing to look at first.
- Verify in Studio (screenshots or the Studio MCP) at several viewport sizes. Don't claim responsive behavior you didn't look at.

## Checks before delivering

1. Squint test: blur the screenshot. Can you still tell what the primary action is?
2. Swap the logo for a different brand's. If the page still fits, it's generic.
3. Look for any of the tells above. For each, fix it or write down why it stays.
4. Inspect the states, not just the screen you designed first.
5. Check contrast ratios for text and controls (4.5:1 for body text as a floor).



---

# Reference: visual-art.md

# Visual art: images, thumbnails, banners, logos, title text, key art

Contents: tells, fixes, text effects, compositing onto existing art, glow and light, palette and hierarchy, checks.

## The tells (what people read as "AI" or "template")

- **Glossy default fill.** A smooth top-to-bottom gradient with a white highlight band across the top third. This is the effect every "game title" tutorial produces. Real lettering has a point of view: flat fill with a hard shade shape, a halftone, a painted highlight on one edge, a texture.
- **Glow on everything, haze over everything.** A soft colored cloud around every element, or a rainbow smear across the sky from a string of lights. Glow that doesn't come from a visible source, or that tints a large area, looks fake immediately.
- **Sparkles and four-point stars stuck on as seasoning.** If a sparkle is not on a surface that would catch light, it's decoration for its own sake.
- **Uniform everything.** Same stroke width on every shape, same blur radius on every shadow, same size and spacing on every repeated element, everything centered.
- **Procedural perfection.** Evenly spaced, identical, perfectly smooth, perfectly aligned. Real objects have gravity, wear, tolerance.
- **Mismatch with the source.** The new element is sharper, cleaner, more saturated or more heavily lit than the art around it, or has a different outline weight. It reads as pasted on.
- **Everything at the same level of detail**, so the eye has nowhere to land first.
- **Generated-image giveaways** (if an image model is involved): garbled or misspelled text, waxy skin, melted hands and props, impossible reflections, over-clean "cinematic" teal and orange grade, soft vignette on everything, symmetrical faces.

## Fixes

- **Anchor to the source.** Before adding anything, sample the source: its 4 to 6 main colors (take real pixel values), outline color and thickness, grain or halftone, lighting direction, level of detail. New elements use those, not new ones. If the art has navy outlines around cream shapes, the new text should have an outline of that navy and a weight in the same range.
- **Vary with a reason.** Spacing jitter of a few percent, small size changes, tilt driven by gravity or slope. Not random noise: the variation should be explainable by physics or by hand.
- **Give light a source and a falloff.** The bright thing glows, the glow is tighter near it and fades quickly, nearby surfaces pick up a little of its color, the rest of the frame is untouched. Per-emitter glow, not a global haze.
- **Contact and occlusion.** Things that sit on or hang from other things need a contact shadow or an overlap. Floating elements are the fastest tell.
- **Build objects, don't approximate them.** If an element has real structure (lights, signs, ropes, buttons), model it, even simply, rather than faking the look with gradients. See `blender-overlays.md`.
- **Pick fewer colors and use them with intent.** 3 to 5 colors with a clear job each: one dominant, one accent, one for emphasis. The seasonal red-green-gold trio doesn't need all three at full strength in the same element.

## Text and title effects

- Three layers is usually enough: fill, outline, one shadow or extrude. A fourth layer (inner glow, gloss, bevel, outer glow, sparkle) needs a reason.
- Choose or draw lettering with character. A stock chunky font with an effect stack looks like a template. Better: modify the letterforms a little (custom kerning, a few swapped or distorted glyphs, a baseline bounce that follows the logo's rhythm), or match the style of an existing logo's lettering (shape language, spikes, drips, rounding).
- Keep the title's size relationship honest: the logo is the brand, the update text is the headline of this particular image. Neither should bury the other.
- Rotate or skew only if the existing art does, and by a similar angle.
- Check the text at thumbnail size. If the outline merges with the shadow and the letters go muddy, the effect stack is too heavy.

## Compositing new elements onto existing art

- Preserve the original: same dimensions, same file type unless asked, and never overwrite the source. Save new files beside it with a clear suffix.
- If you only have a compressed copy (a JPEG), say so; the output inherits its artifacts.
- Render overlays at 2x or 3x and downscale with a high-quality filter. Resize with **premultiplied alpha** (in Pillow, convert to `RGBa`, resize, convert back) or you get dark fringes on every edge.
- Screen-blend light (glow, bloom) and alpha-composite solid things. Don't alpha-blend glow in saturated color over a blue sky; it goes muddy purple.
- Place elements where the composition has free space and the eye will pass through, and check they don't collide with a focal point (a face, a logo, a crown).
- Keep platform crops in mind (profile photos that cover the bottom-left of a banner, thumbnails that get shrunk to a few hundred pixels).

## Glow, bloom and light, quickly

- Core: bright, tight, near the source. Bloom: wide, faint, additive. Two radii, not one big blur.
- Tint the glow by the emitter, desaturate it slightly toward white at the center.
- Background pixels should only change where the light plausibly reaches.
- Red or saturated glow over a blue background drifts to pink or purple; counter it with a small amount of darkening around the glow edge so the glow reads, or keep it tight.

## Checks before delivering

1. View the whole image small (about 300 px wide). Is there one clear focal point and a readable title?
2. View the new elements at 100% and at 200%. Look for fringes, banding, aliased edges, mismatched outline weight.
3. Toggle the new elements off and on. Does the original still look intact, and do the new elements look like they belong to it?
4. Remove each effect in turn. Keep only what you would miss.
5. Compare against the lazy version in your head (stock gradient text, glow, sparkles). Say what is different.



---

# Reference: writing.md

# Writing: announcements, patch notes, copy, descriptions, replies

Contents: tells, fixes, patch notes and community posts, checks.

Slop prose is text that could belong to any product and says little. Readers notice the rhythm and word choice before they read the content.

## The tells

- **Stock vocabulary**: delve, tapestry, landscape, realm, leverage, seamless, robust, elevate, unlock, empower, supercharge, game-changing, cutting-edge, next-level, journey, "in today's fast-paced world".
- **Constructions**: "It's not just X, it's Y", "Whether you're A or B", rule-of-three lists everywhere, a tidy summary sentence at the end of every paragraph, rhetorical questions followed by answers.
- **Rhythm**: every sentence about the same length, every paragraph about the same shape, bold lead-in labels on every bullet, headings on text that needs none.
- **Punctuation habits**: heavy em dashes, many colons, ellipses for drama.
- **Emoji as structure**: a rocket on the header, a sparkle on the benefit, a checkmark on every line.
- **Fake enthusiasm**: "We're thrilled to announce", stacked exclamation marks, "exciting new features".
- **Empty framing**: openers that praise the question, closers like "I hope this helps" and "Let me know if you have any questions".
- **Vagueness**: improved performance, enhanced experience, various fixes, many new things.

## Fixes

- **Say the concrete thing.** Numbers, names, before and after. "Rebounds now respect box-out position" beats "improved rebounding".
- **Cut the opener and the closer.** Start with the content, stop when it's said.
- **Vary the rhythm.** Mix short and long sentences. Let some paragraphs be one line.
- **Use the user's voice.** Look for samples (their previous posts, their Discord announcements, their commit style). Match vocabulary, punctuation, capitalization and level of formality. If their community writes casually in lowercase, write that way; don't impose polish.
- **Prefer plain words.** "use", not "utilize"; "start", not "embark".
- **One idea per sentence, one purpose per paragraph.** If a sentence repeats the previous one in other words, delete it.
- **Formatting only when it helps**: lists for parallel items people will scan, headings for long documents, nothing decorative.

## Patch notes and community posts

- Lead with what the player cares about most, then the rest grouped by area (gameplay, maps, cosmetics, fixes).
- Each line: what changed and, if it isn't obvious, why it matters. Include real values when balance changed ("shot clock 24s to 20s").
- Credit the community where a report or suggestion drove the fix.
- Skip filler like "we've been working hard"; show it through the content.
- Save hype for one line at most, in the user's voice. Time-limited events state dates and times with a timezone.
- Don't invent features, numbers or release times. If details are missing, ask or mark them clearly.

## Checks before delivering

1. Paste the sentence into a different product's announcement. If it fits, rewrite it with a specific detail.
2. Search for the stock vocabulary and constructions above.
3. Read it aloud. If it sounds like a brochure, cut the adjectives.
4. Compare with a sample of the user's own writing. Does it sound like them?
5. Check every claim, number and date against the source.
