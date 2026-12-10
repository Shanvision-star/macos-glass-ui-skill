# macOS Glass UI Skill

**Apple-inspired frosted glass, optical controls and refined typography for Web projects and AI agents.**

Version **3.0.0-rc.1** | Independent project | Not affiliated with or endorsed by Apple.

A portable design skill with an opt-in CSS/ES module core, a standalone interactive playground, and an executable browser acceptance contract. Web approximations, not the native Liquid Glass renderer or physical refraction. No runtime dependencies, telemetry, or external services.

## Quick start

1. Open `playground/index.html` locally in a modern browser. Adjust material, motion, density and theme. Copy the CSS tokens. Clipboard permissions may require manual copying.
2. For an agent, copy the entire `skills/macos-glass-ui/` directory into the agent's configured Skills directory (for example, `$CODEX_HOME/skills/` or `.agents/skills/` where supported). Preserve references and assets. Ask it to use the `macos-glass-ui` skill to audit or integrate glass in the host app.
3. For a Web app, copy `glass.css` and `glass.mjs` from `skills/macos-glass-ui/assets/` into the project and mount a scoped root. If using a package manager, install this extracted folder via `npm install /absolute/path/to/macos-glass-ui-skill`; no npm registry publication is implied. The package is intentionally private to prevent accidental registry publishing.

```html
<link rel="stylesheet" href="./glass.css">
<section data-mg-root>
  <div data-mg-material="frost">Navigation</div>
  <button data-mg-control="regular" aria-pressed="false">Explore</button>
  <article data-mg-material="solid">Readable content</article>
</section>
<script type="module">
  import { mountGlass } from './glass.mjs';
  const dispose = mountGlass(document.querySelector('[data-mg-root]'));
  // Call dispose() when the root is removed; the host owns all actions and ARIA state.
</script>
```

Serve the files over localhost or your app server for module imports. No build step is needed for the standalone playground. The core intentionally uses low-specificity selectors; import it after a reset and adjust the host cascade deliberately. For React, Vue and Svelte, see `adapters/` (integration examples, not verified framework builds). Independent roots may be mounted repeatedly; nested roots are isolated by design.

## Design contract

| Material | Role |
|---|---|
| M0 `solid` | content, reading, dense data |
| M1 `frost` | navigation, toolbar, context |
| M2 `regular` | controls with localized light and edge effects |
| M3 `clear` | exceptional controls over a controlled backdrop |

Root attributes: `data-mg-theme="light"` or `"dark"` (omitted follows system), `data-mg-mode="solid"` for opaque materials, `data-mg-motion="off"` or `"show"` (default working motion). Respect system preferences and preserve native focus and semantics. Use M3 only after contrast review. `--mg-*` variables expose material and geometry parameters. The core does not impose a global layout or font; typography and responsive guidance live in the Skill references. Optionally import `skills/macos-glass-ui/assets/controls.css` after `glass.css` for opt-in compact/standard/large control geometry, 44px touch minimum, thin-film M2 and quiet icon controls. See [control geometry](skills/macos-glass-ui/references/controls.md). The original core and default sizing remain unchanged.

## Development and tests

```sh
npm run build
npm run check
python -m pip install -r requirements-dev.txt
python -m playwright install --with-deps chromium firefox webkit
npm test
```

The checked-in HTML is generated from `playground/source.html` and the shared core. Never edit the generated copy separately. The test harness writes `test-results.json`, and exits nonzero on FAIL or UNRUN. For a local Chromium-only check set `MG_ENGINES=chromium`; optionally set `MG_CHROMIUM_EXECUTABLE` to an installed Chromium executable. A scoped run is not the full release gate.

See `RELEASE-STATUS.md` for actual results and remaining gates, and `README.zh-CN.md` for Chinese instructions. Public source preview. MIT is proposed; licensing is pending explicit rights/owner confirmation. No open-source license is granted by this preview. Apple and macOS are referenced descriptively; no Apple assets or fonts are distributed.
