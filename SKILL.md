---
name: no-slop
version: 1.1.0
description: Make work look and read like a person with taste made it, not like AI output or a vibecoded first draft. Use this whenever the user says something looks "AI", "slop", "sloppy", "vibecoded", "generic", "cheap", "template-y", "soulless", "ass", or asks to make something look more polished, professional, handmade, original or less obvious. Also use it proactively before delivering any visual or written work where default choices are likely, including thumbnails, banners, logos, key art, title text, 3D renders and Blender work, image compositing, UI, web pages, game and Roblox UI, HUDs, patch notes and announcements, copy, and code that is meant to be shown or shipped. If the user gives feedback like "looks too AI", "make it less generic" or "this feels vibecoded", load this skill before changing anything.
---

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
