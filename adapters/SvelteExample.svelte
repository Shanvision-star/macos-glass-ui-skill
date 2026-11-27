<script>
import { mountGlass } from 'macos-glass-ui-skill';
import 'macos-glass-ui-skill/glass.css';
function glass(node) { const dispose = mountGlass(node); return { destroy: dispose }; }
</script>
<section use:glass data-mg-root><button data-mg-control="regular">Explore</button></section>
