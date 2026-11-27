# Materials and motion / 材质与动效
Independent Web approximation, not a native Apple renderer or physical refraction.

| Level | Role | Light starting point | Blur |
|---|---|---|---|
| M0 solid | reading, tables, dense content | opaque | 0 |
| M1 frost | navigation, search toolbar | .74 tint | 24px |
| M2 regular | local controls | .38 tint | 8px |
| M3 clear | special controls on predictable backdrop | .12 tint | 1.25px |

These are project-selected CSS values, not Apple constants. Dark theme increases film opacity; clear requires human contrast review over all permitted backgrounds. Use semantic controls and selected underline; never rely on transparency or animation to convey state. CSS pseudo-elements provide gradient rim, inset light and local tilt; they do not change hit geometry. Work motion: 140ms hover, 100ms press, 220ms selection. Show motion: optional 1800ms. Avoid decorative full-screen animations. Disable nonessential motion on system preference; manual solid and system high contrast/transparency preferences suppress optics. Unsupported blur uses solid baseline. Browser reduced-transparency support varies: always expose manual solid preference. App must ensure contrast (normal text 4.5:1, large 3:1, relevant controls 3:1) on actual composite backgrounds. Native Apple references: https://developer.apple.com/design/human-interface-guidelines/materials and https://developer.apple.com/design/human-interface-guidelines/accessibility . No affiliation or endorsement.
