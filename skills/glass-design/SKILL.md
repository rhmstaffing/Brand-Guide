---
name: "glass-design"
description: "Use for any RHM design with a glass, frosted, liquid glass, or 3D glass look (web, print, social, slides, backgrounds, image prompts), and whenever the user shares new glass reference images."
---

# RHM Glass Design

This skill covers every glass-style design for RHM Staffing: web pages, dashboards, slides, social posts, flyers, email headers, backgrounds, and prompts for generated imagery. Everything uses the RHM Staffing design system (the "RHM Staffing Solutions" Design System artifact). Use its tokens, not made-up colors.

## The #1 rule: references convert to RHM colors or clear

The user collects outside reference images (mostly Adobe Stock) for their **look**: shape, lighting, depth, composition. Never copy a reference's colors. Every color in a reference becomes an RHM color or clear glass. No purple, magenta, pink, red, orange, or rainbow in final work.

### Color conversion map

| Reference color | Convert to |
|---|---|
| Black / near-black background | `rhm-ink` #060F1A |
| Deep navy / indigo background | `rhm-navy` #02195C (or ink-to-navy gradient) |
| Royal / electric blue | `rhm-blue` #084FA3, `blue-400` #3F84CB |
| Cyan / aqua / teal | `rhm-sky` #52C0E4, `sky-200` #A8DFF1 |
| Purple / violet / indigo glow | `blue-400` #3F84CB or `rhm-blue` |
| Magenta / hot pink neon edge | `rhm-sky` #52C0E4 glow |
| Lavender / periwinkle wash | `blue-100` #D8E8F7 or `sky-100` #D3EFF9 |
| Red / orange / coral shapes | `rhm-blue` (main shape) and `rhm-navy` (shadow side), or clear glass |
| Rainbow / prism / chromatic edges | Clear glass with white and `sky-200` edge highlights only |
| Gold / amber circuit traces | `rhm-sky` or white at 60% |
| Light gray / white backgrounds | `gray-50` #F5F7F9, `gray-100` #ECEFF2, white |
| Silver / chrome | `rhm-silver` #BEC3C8 to white |

"Clear" means colorless glass: you see the RHM background through it, with white edge highlights and a soft shadow. When unsure, go clear.

## RHM glass tokens

Always start from these (from tokens.json):

**Glass fills and rings**
- Dark glass: fill `rgba(18,22,30,0.42)`, ring `rgba(255,255,255,0.18)` (default)
- Light glass: fill `rgba(255,255,255,0.38)`, ring `rgba(255,255,255,0.70)`
- Brand glass: fill `rgba(8,79,163,0.30)`, ring `rgba(82,192,228,0.45)`
- Glass card on photos: `surface-glass` `rgba(255,255,255,0.10)` with 16px blur

**Effects**
- `glass-blur` 24px, `glass-saturate` 180% (LiquidGlass)
- `blur-glass` 16px (simple glass cards)
- `glass-edge-highlight`: `inset 0 1px 0 rgba(255,255,255,0.45), inset 0 0 0 0.5px rgba(255,255,255,0.12), inset 0 12px 24px -12px rgba(255,255,255,0.22)`
- `glass-edge-shade`: `inset 0 -1px 0 rgba(255,255,255,0.10), inset 0 -14px 20px -14px rgba(0,0,0,0.28)`
- `glass-drop`: `0 8px 15px rgba(0,0,0,0.02), 0 18px 40px rgba(2,10,30,0.28)`
- `glass-drop-lift` (hover): `0 12px 22px rgba(0,0,0,0.06), 0 28px 60px rgba(2,10,30,0.38)`

**Radius**: `glass-radius` 28px for glass panels, `glass-radius-pill` 999px for bars. Regular cards stay at 8px, feature panels 14px. Don't round everything.

**Type on glass**: RHM Title (caps) for heroes, Josefin Sans for headings, Google Sans for body. White (`text-on-dark`) and `#C9D6E6` (muted) on dark glass. `rhm-ink`/`rhm-navy` headings and `gray-700` body on light glass. Eyebrows: Sky on dark, RHM Blue on light.

**Buttons**: primary actions are solid (`rhm-blue` on light, `rhm-sky` with ink label on dark heroes). Never make the main CTA glass.

## Liquid Glass kit (from the user's Figma file, Dec 2026)

The user copied 9 Apple-style Liquid Glass elements into Figma (file Q12Yvu4S2jL3OOXcXJQOEn). Every glass element is built from 2 stacked layers of the same size and radius: a "Fill + Shadow" layer and a "Glass Effect" layer. The source is neutral gray/white, so it already counts as clear glass. Only swap black shadows and scrims to RHM ink/navy tones.

### Shared edge recipe (all variants)
- Hairline ring: drop shadow 0 0, spread 0.5, gray (204 to 232) at 100%, Linear Burn.
- Side edges: two drop shadows, x -1.25 and +1.25, spread -0.75, gray 208/219, Linear Burn. Gives the thin bright left/right rim.
- Inner light: inner shadows spread -40, y +40 and -40, gray 40 in Linear Dodge (brightens top and bottom lip), plus one y +40, blur 30, gray 230 Linear Burn (off on Regular).
- Figma native GLASS effect: refraction 0.7, depth 30, dispersion 0.2, splay 0.2, light angle 0. Blur and light intensity change per variant (below).

### Variants
| Element | Size / radius | Fill + Shadow | Glass Effect | Use for |
|---|---|---|---|---|
| Liquid Glass - Clear | 160, r23 (notifications r24) | gray 16 at 100% Linear Dodge + white 4% Luminosity; drop 0 8 blur 15 black 2% | blur 6, light 0.4 | Clear panels over photos or busy RHM gradients. Dark-glass look. |
| Liquid Glass - Regular (Large/Medium), Light | 160, r34 | white 70% Lighten + gray 191 10% Darken; drop 0 8 blur 48 black 25% | white Multiply fill, blur 16, light 0.25 | Light frosted cards, sheets, modals. |
| Liquid Glass - Regular - Small (button) | 48, pill r1000 | black 25% + white 25% + gray 68 60% Linear Dodge + gray 248 20% Luminosity | blur 6, light 0.25 | Round icon buttons, toolbar chips. Props: Active, Prominent. |
| Notification - Collapsed | 386x66, r24 | Clear glass + 38px icon, white title/description, time text gray 77 Linear Dodge | | Toasts, alerts, activity rows. |
| Notification list (stacked) | 402 wide | stack of Clear notifications; collapsed stacks show 8px "banner" peeks of narrower copies (354, then 334 wide) behind; soft shadow rect black 5% Linear Burn, layer blur 100 | | Feeds, recent activity, multiple alerts. |
| Overlay (Light) | r30 | black 25% + black 5% Linear Burn | | Dim scrim behind a glass modal. |
| Scroll Edge - Hard | top edge | white 85%, bottom hairline black 5%, background blur 6 | | Sticky headers on light pages. |
| Scroll Edge - Soft | top edge | progressive background blur 10 plus a blur-100 layer at 90%, masked by a top-to-bottom black-to-clear gradient | | Content fading under a nav bar. |

### RHM conversion for this kit
- Black drop shadows become `rgba(2,10,30,…)` (same family as `glass-drop`). Keep the same opacities.
- Overlay scrim becomes `rgba(6,15,26,0.30)` (`rhm-ink`).
- Notification time/secondary text becomes `#C9D6E6`; titles stay white.
- For brand tint, put the Clear recipe over an `rhm-navy`/`rhm-blue` background, or add a `rgba(8,79,163,0.30)` layer (brand glass). Never tint the glass itself with non-RHM color.

### In Figma
When building in Figma, rebuild the 2-layer structure (Fill + Shadow under Glass Effect, same radius) and use the native GLASS effect with the numbers above, rather than a plain background blur. Reuse instances from the user's file when it's available.

### CSS approximation (web)
Blend modes and the Figma GLASS effect don't map 1:1 to CSS, so these are close approximations:

```css
.lg-clear {
  background: rgba(255,255,255,0.06);
  -webkit-backdrop-filter: blur(6px) saturate(180%);
  backdrop-filter: blur(6px) saturate(180%);
  border-radius: 24px;
  box-shadow: 0 0 0 0.5px rgba(255,255,255,0.35), -1.25px 0 0 -0.75px rgba(255,255,255,0.30), 1.25px 0 0 -0.75px rgba(255,255,255,0.30), inset 0 1px 0 rgba(255,255,255,0.40), inset 0 -1px 0 rgba(255,255,255,0.15), 0 8px 15px rgba(2,10,30,0.02);
  color: #fff;
}
.lg-regular {
  background: rgba(255,255,255,0.62);
  -webkit-backdrop-filter: blur(16px) saturate(180%);
  backdrop-filter: blur(16px) saturate(180%);
  border-radius: 34px;
  box-shadow: 0 0 0 0.5px rgba(219,219,219,0.9), -1.25px 0 0 -0.75px rgba(255,255,255,0.8), 1.25px 0 0 -0.75px rgba(255,255,255,0.8), inset 0 1px 0 rgba(255,255,255,0.7), 0 8px 48px rgba(2,10,30,0.25);
  color: #060F1A;
}
.lg-button { width: 48px; height: 48px; border-radius: 999px; background: rgba(255,255,255,0.30); -webkit-backdrop-filter: blur(6px) saturate(180%); backdrop-filter: blur(6px) saturate(180%); box-shadow: 0 0 0 0.5px rgba(232,232,232,0.8), inset 0 1px 0 rgba(255,255,255,0.5), 0 8px 15px rgba(2,10,30,0.02); }
.lg-scrim { background: rgba(6,15,26,0.30); }
.lg-edge-hard { background: rgba(255,255,255,0.85); -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px); border-bottom: 1px solid rgba(2,10,30,0.05); }
.lg-edge-soft { -webkit-backdrop-filter: blur(10px); backdrop-filter: blur(10px); -webkit-mask-image: linear-gradient(#000, transparent); mask-image: linear-gradient(#000, transparent); }
```
The fallback and reduced-transparency rules under "Building by medium" apply to these classes too.

## Reference library (style families)

The user's references grouped by look. When building, pick a family and describe it in RHM colors.

### 1. Line-map backgrounds
- City street map, white roads on gray (AdobeStock_202495480). RHM: white lines on `gray-50`/`gray-100`. Good quiet background for light sections and print.
- Glowing world map outlines on dark (AdobeStock_175581721). RHM: `rhm-sky` outline glow, land filled `rhm-navy` at low opacity, on `rhm-ink`. Good for "nationwide" or coverage messaging.

### 2. Frosted panel fields (light)
- Rows of floating frosted squares, blue-to-sky inside, pale blue background (AdobeStock_2105722915, AdobeStock_2105723041). RHM: panels fade `rhm-blue` to `sky-200` to white, background `blue-50` to `sky-100`. 2105723041 leaves open space on the right for headline copy; use that layout for banners and headers.

### 3. Clear sheets on soft gradient
- Clear glass sheets with thin bright edges over a cyan/lavender blur (AdobeStock_2189442809). RHM: background `sky-100` to `blue-100` to white, sheets clear with white edges. Light, clean, corporate.

### 4. Glass lens over color shapes
- Clear glass disk overlapping solid red spheres on white (AdobeStock_2039563593). RHM: spheres `rhm-blue` and `rhm-navy`, background `gray-50`, glass lens clear.
- Overlapping glass circles with purple/orange/magenta glow (AdobeStock_1990297723). RHM: circles glow `rhm-sky` and `blue-400` on `rhm-navy` to `rhm-ink`.

### 5. Dark glass slabs with lit edges
- Floating clear shards with violet edge light on navy (AdobeStock_2193525930). RHM: edges `rhm-sky` and white, background `rhm-navy` to ink.
- Stacked sheets with magenta/cyan edges (AdobeStock_2014120312 style, 768180341 stack). RHM: all edges `rhm-sky` and `blue-400`, bg `rhm-navy`.
- Three stacked rounded slabs with neon edges (AdobeStock_1990297498). RHM: top `rhm-sky`, middle `blue-400`, bottom `rhm-blue` edges on `rhm-ink`. Good for "layers", "steps", tiers.
- Flat dark glass tiles on black (AdobeStock_2055006118). RHM: `rhm-ink` base, tile edges white and `blue-400`, no orange reflections.

### 6. Hero glass objects
- Glass sphere with ribbon cutouts (AdobeStock_482706882), glass ring (AdobeStock_795193742). RHM: clear glass on `rhm-ink`, edge light `rhm-sky` and white only, no rainbow. Use as a single centered hero object or icon-scale accent.
- Glass tray with lit paths and circuit traces (AdobeStock_2247756389). RHM: tray clear, paths `rhm-sky`, inner panels `rhm-blue` to `rhm-navy`, traces white or sky. Good for process, tech, or systems stories.

### 7. Fluid / liquid glass
- Blurred glass knot (AdobeStock_768180521) and liquid chrome swirl (AdobeStock_2198291901). RHM: `rhm-navy`, `blue-400`, `sky-200` and white highlights on ink. Use as full-bleed backgrounds behind white text or glass cards. Keep text areas calm (darken behind copy).

### 8. Fluted / ribbed glass
- Blue light wave behind vertical fluted glass (AdobeStock_2176529768). RHM: already close. Wave `rhm-sky` to white, field `rhm-blue` to ink.
- Diagonal glossy bars in purple/blue (AdobeStock_1124728297). RHM: bars shade `rhm-ink` to `rhm-navy` to `blue-400` to `sky-200`, no purple.
- White diagonal slats opening to a blue glass center (AdobeStock_1472715125). RHM: slats white/`gray-100`, center `rhm-blue` to `sky-200`. Great light-mode hero.

## Where the glass files are

RHM glass backgrounds and animated glass elements, already converted to RHM colors. Use these before recoloring a stock reference.

SharePoint folder: [01 Brand Guidelines & Assets > Backgrounds](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds) (animated ones in its GIFs folder).

| File | GitHub | SharePoint |
|---|---|---|
| `fluid-blue-swirl.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/fluid-blue-swirl.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/fluid-blue-swirl.jpg) |
| `fluid-blue-violet.png` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/fluid-blue-violet.png) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/fluid-blue-violet.png) |
| `fluid-blue-wave.png` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/fluid-blue-wave.png) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/fluid-blue-wave.png) |
| `fluid-liquid-glass.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/fluid-liquid-glass.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/fluid-liquid-glass.jpg) |
| `fluid-sky-wave.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/fluid-sky-wave.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/fluid-sky-wave.jpg) |
| `fluted-blue-glow.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/fluted-blue-glow.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/fluted-blue-glow.jpg) |
| `fluted-glass.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/fluted-glass.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/fluted-glass.jpg) |
| `fluted-wave-line.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/fluted-wave-line.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/fluted-wave-line.jpg) |
| `glass-circles-dark.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/glass-circles-dark.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/glass-circles-dark.jpg) |
| `glass-circles-light.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/glass-circles-light.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/glass-circles-light.jpg) |
| `glass-diagonal-bars.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/glass-diagonal-bars.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/glass-diagonal-bars.jpg) |
| `glass-grid-light.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/glass-grid-light.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/glass-grid-light.jpg) |
| `glass-panels-light.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/glass-panels-light.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/glass-panels-light.jpg) |
| `glass-panes-dark.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/glass-panes-dark.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/glass-panes-dark.jpg) |
| `glass-ring.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/glass-ring.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/glass-ring.jpg) |
| `glass-stacked-plates.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/glass-stacked-plates.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/glass-stacked-plates.jpg) |
| `glass-texture.jpg` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/glass-texture.jpg) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/glass-texture.jpg) |
| `element_glass_lens_orb.gif` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/motion/GIFs/element_glass_lens_orb.gif) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/GIFs/element_glass_lens_orb.gif) |
| `element_glass_notification.gif` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/motion/GIFs/element_glass_notification.gif) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/GIFs/element_glass_notification.gif) |
| `element_glass_stacked_slabs.gif` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/motion/GIFs/element_glass_stacked_slabs.gif) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/GIFs/element_glass_stacked_slabs.gif) |
| `background_fluted_glass.gif` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/GIFs/background_fluted_glass.gif) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/GIFs/background_fluted_glass.gif) (lighter copy, every other frame) |
| `background_glass_bars.gif` | [GitHub](https://github.com/rhmstaffing/Brand-Guide/blob/main/assets/backgrounds/GIFs/background_glass_bars.gif) | [SharePoint](https://rhmstaffing.sharepoint.com/sites/Marketing/Shared%20Documents/01%20Brand%20Guidelines%20%26%20Assets/Backgrounds/GIFs/background_glass_bars.gif) (lighter copy, every other frame) |

Code and docs (GitHub only): `components/brand/LiquidGlass.jsx`, `components/brand/glass.card.html`, `guidelines/brand/glass.html`, `guidelines/brand/glass-tokens.html`.

Liquid Glass kit exports (Apple community SVGs): [Figma - Liquid Glass folder in OneDrive](https://rhmstaffing-my.sharepoint.com/personal/vvergara_rhmstaffing_net/Documents/Dashboards%20%26%20Data/Dashboard%20Reporting/Figma%20-%20Liquid%20Glass). Figma file key Q12Yvu4S2jL3OOXcXJQOEn.

The Adobe Stock reference images named in the Reference library are look references only and are not stored in SharePoint or GitHub.

## Building by medium

### Web, dashboards, HTML artifacts
- Load RHM tokens as CSS variables. Glass panel:

```css
.glass {
  background: rgba(18,22,30,0.42);
  -webkit-backdrop-filter: blur(24px) saturate(180%);
  backdrop-filter: blur(24px) saturate(180%);
  border: 1px solid rgba(255,255,255,0.18);
  border-radius: 28px;
  box-shadow: inset 0 1px 0 rgba(255,255,255,0.45), inset 0 0 0 0.5px rgba(255,255,255,0.12), inset 0 12px 24px -12px rgba(255,255,255,0.22), inset 0 -1px 0 rgba(255,255,255,0.10), inset 0 -14px 20px -14px rgba(0,0,0,0.28), 0 8px 15px rgba(0,0,0,0.02), 0 18px 40px rgba(2,10,30,0.28);
  color: #fff;
}
.glass--light { background: rgba(255,255,255,0.38); border-color: rgba(255,255,255,0.70); color: #060F1A; }
.glass--brand { background: rgba(8,79,163,0.30); border-color: rgba(82,192,228,0.45); color: #fff; }
```

- Glass needs a rich background behind it: an RHM gradient, blurred RHM color blobs, a converted reference image, or a grain photo. Never glass on flat white.
- Fallbacks are required:

```css
@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) {
  .glass { background: rgba(6,15,26,0.92); }
  .glass--light { background: rgba(255,255,255,0.95); }
}
@media (prefers-reduced-transparency: reduce) {
  .glass, .glass--light, .glass--brand { backdrop-filter: none; -webkit-backdrop-filter: none; background: #02195C; }
  .glass--light { background: #fff; }
}
```

- Limit to about 8 blurred elements on screen. Animate transform and opacity, never the blur.
- Focus ring on every control: `0 0 0 3px rgba(82,192,228,0.45)`.

### Slides, social posts, flyers, print, email headers
- Pick one style family above as the background, recolored to RHM.
- Fake the glass with shapes: a rounded rectangle filled at the glass fill opacity, a 1px white border at 18 to 70% opacity, and a soft drop shadow. In Canva or Adobe Express use transparency plus the blur/frosted effect where available.
- Keep headline areas calm: copy goes on solid RHM color, on a glass card, or on the empty side of the image (like AdobeStock_2105723041).
- Print: avoid tiny white text on busy glass. Test at actual size. Dark glass prints muddy, so lift background brightness slightly or use light glass for print.

### Using a reference image directly
- If the user wants the stock image itself in a design, recolor it to RHM first (hue shift purples/pinks/reds to RHM blue, desaturate rainbows, darken blacks to `rhm-ink`). Adobe tools (image adjustments) can do this. Check the result against the conversion map before using it.
- Only use stock the user has licensed. Preview files with watermarks are reference only.

### Prompts for generated glass imagery
Describe the reference family in RHM colors, for example:
"3D render of floating clear frosted glass panels, soft studio lighting, colors limited to deep navy #02195C, royal blue #084FA3, sky blue #52C0E4 and white, pale blue background, no purple, no pink, no rainbow, clean corporate, copy space on the right."

## Readability and brand checks

- Body text hits 4.5:1 contrast against the worst spot behind it.
- No thin type on glass; Google Sans 400+.
- Status colors (green, amber, red) are for status only, never decoration.
- Heroes: RHM Title in caps, 1 to 3 lines.
- Don't stack more than 2 glass layers.

## When the user sends new references

1. Look at each image and place it in an existing family, or start a new family if the look is genuinely different.
2. Write a one-line description plus its RHM conversion using the color map, and note the file name.
3. Propose an update to this skill (propose_skills with edits) adding the new entries to the Reference library. Keep each entry to one or two lines.
4. Don't change the conversion rules unless the user asks.

## Final check before delivering

1. Every color is an RHM token or clear. Scan for purple, pink, red, orange, rainbow.
2. Text contrast passes on every glass surface.
3. Main CTA is solid, not glass.
4. Web: fallback CSS is in, blur count is low, checked at mobile width.
5. Print/social: checked at real size.