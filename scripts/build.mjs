import {readFileSync,writeFileSync} from 'node:fs';
const url=p=>new URL('../'+p,import.meta.url);
const css=readFileSync(url('skills/macos-glass-ui/assets/glass.css'),'utf8');
const js=readFileSync(url('skills/macos-glass-ui/assets/glass.mjs'),'utf8');
const template=readFileSync(url('playground/source.html'),'utf8');
if(!template.includes('/* CORE_CSS */')||!template.includes('/* CORE_JS */'))throw Error('Missing build slots');
writeFileSync(url('playground/index.html'),template.replace('/* CORE_CSS */',()=>css).replace('/* CORE_JS */',()=>js));
