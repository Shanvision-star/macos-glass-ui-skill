---
name: macos-glass-ui
description: Design, integrate, or audit Apple-inspired macOS frosted and optical glass Web interfaces with restrained materials, typography, adaptive layouts, and testable interaction. Use for existing Web apps, component systems, or glass UI prototypes; not native Apple rendering or backend-only tasks.
---
# macOS Glass UI
1. Inspect the host framework, theme, CSS cascade, accessible names, target sizes, and layout before editing. Preserve existing business logic, branding, and navigation. Do not convert all surfaces to glass.
2. Read [materials](references/materials.md), [typography](references/typography.md), [responsive](references/responsive.md), and [acceptance](references/acceptance.md) as relevant. Use M0 solid for content, M1 frosted for navigation, M2 regular for selected controls, and M3 clear sparingly with a controlled backdrop.
3. Reuse `assets/glass.css` and `assets/glass.mjs` within `data-mg-root`. Import CSS once; mount on a real DOM node and dispose on unmount. Keep layout and semantics host-owned. Integrate manually with local CSS/module files, not a remote CDN. Honor host variables and user preferences; explicit solid mode is mandatory.
4. Apply the type and spacing scales only when requested or consistent with host tokens. Prefer logical properties, flexible layout, container queries with fallback, and stable button geometry. Never animate actual click targets. Provide readable text at each supported theme, size, and material.
5. Adapt the provided acceptance contract to synthetic fixtures; test actual routes and relevant input types. Report observed pass/fail/unrun separately. CSS computed styles are not proof of optical quality, native equivalence, accessibility, or performance. Capture browser-specific visual evidence and require human review before release.
6. Report files changed, install/use instructions, tested environments, known limitations, privacy and licensing checks. Do not publish private names, assets, URLs, or data. Do not claim an unrun test passed.
