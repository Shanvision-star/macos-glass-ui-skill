import {readFileSync} from 'node:fs';import {mountGlass} from '../skills/macos-glass-ui/assets/glass.mjs';
if(typeof mountGlass!=='function')throw Error('SSR import failed');
const r=p=>readFileSync(new URL('../'+p,import.meta.url),'utf8');
const expected=r('playground/source.html').replace('/* CORE_CSS */',()=>r('skills/macos-glass-ui/assets/glass.css')).replace('/* CORE_JS */',()=>r('skills/macos-glass-ui/assets/glass.mjs'));
if(expected!==r('playground/index.html'))throw Error('Generated demo is stale');
console.log('SSR import and single-source build verified');
