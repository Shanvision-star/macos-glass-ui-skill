# Control geometry and thin optics / 控件几何与薄膜光学

Use the optional `assets/controls.css` **after** `assets/glass.css`; retain the original module and defaults. Opt in per control, never globally shrink existing interfaces. These Web design presets are independent starting values, not Apple native metrics. A screenshot or measured CSS property alone is not evidence of visual quality.

## 1. Separate icon, visual surface, and actual target

| Preset | Fine-pointer desktop target | Touch, coarse or hybrid pointer | Glyph |
| --- | --- | --- | --- |
| `data-mg-size="compact"` | 36px minimum | 44px minimum | 18px desktop / 20px touch |
| `data-mg-size="standard"` | 40px minimum | 44px minimum | 20px |
| `data-mg-size="large"` | 48px minimum | 48px minimum | 20px |
| no size attribute | original core behavior | original core behavior | host-owned |

Icon-only buttons use `data-mg-icon` and a square target; supply a real accessible name, not only a tooltip. Use `data-mg-glyph` on a consistent 24×24 SVG viewBox. Start with ~1.7–2 units of stroke width, round joins/caps when appropriate; review actual rasterized weight and optical alignment, not just mathematical centers. Icons with a small visible mark retain the entire button hit area. Text buttons grow with localized labels and font settings; never truncate essential labels to fit a rigid width. Use ~7px icon-label gap, 12px inline padding, 6–8px between compact actions, and ~12–16px between logical groups as starting values. Keep group gaps greater than internal gaps; prefer existing host tokens.

The desktop density exception is explicitly opt-in; use 44×44px or larger whenever touch may be present, input is uncertain, or the action needs more target area. `data-mg-input="touch"` on a root forces the touch size policy; coarse/any-coarse media queries also enlarge the target. Measure the real target, including long labels, and avoid overlapping hit regions. Do not animate the element's target or change font weight, padding, border width or intrinsic width in hover/press/toggle states. Core optics animate decorative layers only.

## 2. Choose the right surface before choosing blur

- M0 solid for reading and dense data; M1 frost for toolbar/navigation surfaces; M2 for actionable local controls. M3 clear remains exceptional.
- `data-mg-control="regular" data-mg-optical="thin"` is an optional M2 trial: 5.5% light film / 7% dark film, 1.25px blur, subtle contact shadow, with the original directional rim and pointer feedback. It does not add refraction or replace M2's default 38% light film/8px blur.
- `data-mg-treatment="quiet"` on an icon-only control removes the permanent capsule at rest; hover, focus, press and selected/open state can reveal the original surface. Persistent semantic state and a durable selected mark or boundary remain mandatory. Common secondary actions (bookmark, refresh, previous/next) are candidates, not a universal rule.
- Preserve contrast over the actual host background. Compare a flat neutral surface and a real content-backed toolbar; do not add arbitrary colored gradients, decorative stripes or blobs to force the effect. If thin film fails readability, choose thicker material or solid mode.
- Avoid giving every control the same prominence: use a clearly discoverable label for unfamiliar or critical actions, retain secondary icons only when unambiguous, and keep destructive actions separate and explicitly named. A selected or busy state cannot depend on a fleeting glint alone.

## 3. Integrate

```html
<link rel="stylesheet" href="glass.css">
<link rel="stylesheet" href="controls.css">
<section data-mg-root>
  <button data-mg-control="regular" data-mg-size="compact" data-mg-optical="thin">
    <svg data-mg-glyph viewBox="0 0 24 24" aria-hidden="true" fill="none"
      stroke="currentColor" stroke-width="1.75" stroke-linecap="round">
      <path d="M4 6h16M7 12h10m-7 6h4"/>
    </svg>
    <span>Filter</span>
  </button>
  <button data-mg-control="regular" data-mg-size="compact" data-mg-icon
    data-mg-optical="thin" data-mg-treatment="quiet"
    aria-label="Refresh" title="Refresh">
    <svg data-mg-glyph viewBox="0 0 24 24" aria-hidden="true" fill="none"
      stroke="currentColor" stroke-width="1.75" stroke-linecap="round"
      stroke-linejoin="round"><path d="M20 11a8 8 0 1 0-2 6M20 4v7h-7"/></svg>
  </button>
</section>
```

Mount and dispose the original `mountGlass` per the main Skill. Host owns business actions, focus, localization and ARIA. Measure toolbar overflow after font load, resizing, locale and input policy changes; reserve More and preserve state/order. A quiet icon still occupies its entire target in width calculations. For icon-only states without text, supply a persistent visible state indicator and accessible state. For selection, do not create a second concentric capsule around an already materialized control. For actual long labels allow wrapping outside compact toolbars, or offer an explicit labeled overflow presentation.

## 4. Acceptance

Check actual target geometry and glyph size with Playwright on fine pointer, coarse/hybrid pointer and manual touch. Confirm no geometry shift on hover, click, selected state, disabled state and count/label changes; check actual pointer hit, keyboard focus and Space/Enter. Verify computed core material, pseudo-elements and fallback in light/dark, solid, reduced motion, reduced transparency and forced colors; computed values alone do not establish quality. Compare approved before/after screenshots with the same host content, viewport, theme and pointer position. Require human approval of optical quality, icon legibility and target usability before adopting or updating visual baselines. Do not claim Apple equivalence, full cross-browser validation or production readiness from a single-browser fixture.
