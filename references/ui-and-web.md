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
