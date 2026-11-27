# Release candidate status

**3.0.0-rc.1 · 2026-11-26 · Not a stable release.**

| Check | Result |
|---|---|
| Single-source playground build, JS syntax, server-side import | PASS |
| Chromium 144.0.7559.96 (Debian Linux, Python Playwright 1.57.0) | 24/24 PASS |
| Firefox | UNRUN: browser binary not installed |
| WebKit | UNRUN: browser binary not installed |
| React, Vue, Svelte adapters | Examples only; host compilation and browser execution pending |
| Visual snapshot baselines, true-device safe areas and keyboard, screen reader, actual browser zoom | Pending |
| Device performance and real background contrast | Pending |
| Native optical refraction | Not implemented; Web approximation only |
| GitHub Actions | Configuration included; check the Actions tab for the live CI result |
| License | MIT proposed; license grant and rights review pending explicit confirmation |

Browser assertions cover 13 viewports, synthetic fixed-coordinate pointer and touch count changes, focus, resize state, solid/dark preferences, reduced motion, pointer tracking, 200% root font stress, forced colors, scoped CSS, mount/dispose, and page errors. Root-font stress is not equivalent to browser zoom. Touch emulation is not a real device. Results apply only to this fixture and tested browser, not all hosts. The CI gate must not be represented as passing until all required environments run.
