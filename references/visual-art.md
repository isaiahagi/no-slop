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
