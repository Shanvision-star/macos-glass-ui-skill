import { useEffect, useRef } from 'react';
import { mountGlass } from 'macos-glass-ui-skill';
import 'macos-glass-ui-skill/glass.css';
// Import global CSS at the appropriate app entry for frameworks such as Next.js.
export function GlassExample() {
  const root = useRef<HTMLElement>(null);
  useEffect(() => root.current ? mountGlass(root.current) : undefined, []);
  return <section ref={root} data-mg-root><button data-mg-control="regular">Explore</button></section>;
}
