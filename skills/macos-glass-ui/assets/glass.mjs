/** Optional optical enhancement. Host owns events, state, layout, and semantics. SSR-safe import. */
const mounted = new WeakMap();
const keys = ['--mg-x','--mg-y','--mg-rx','--mg-ry','--mg-angle'];
const selector = '[data-mg-control="regular"],[data-mg-control="clear"]';
export function mountGlass(root) {
  if (!root?.matches?.('[data-mg-root]')) throw new TypeError('Expected a data-mg-root element');
  if (mounted.has(root)) return mounted.get(root);
  const doc=root.ownerDocument, win=doc.defaultView;
  if (!win) throw new TypeError('Expected a browser document');
  const ctl=new win.AbortController(), opts={signal:ctl.signal,passive:true};
  const fine=win.matchMedia('(hover:hover) and (pointer:fine)');
  const limited=win.matchMedia('(prefers-reduced-motion:reduce), (prefers-reduced-transparency:reduce), (prefers-contrast:more), (forced-colors:active)');
  const supported=win.CSS?.supports('backdrop-filter','blur(1px)')||win.CSS?.supports('-webkit-backdrop-filter','blur(1px)');
  let active=null,frame=0,x=0,y=0;
  const usable=el=>el?.isConnected&&el.closest('[data-mg-root]')===root&&el.matches(selector)&&!el.matches(':disabled')&&!el.closest('[inert],[aria-disabled="true"]')&&root.dataset.mgMode!=='solid'&&root.dataset.mgMotion!=='off'&&supported&&fine.matches&&!limited.matches;
  function clear(){if(frame)win.cancelAnimationFrame(frame);frame=0;if(active){active.removeAttribute('data-mg-pointed');for(const k of keys)active.style.removeProperty(k);active=null;}}
  function render(){frame=0;if(!usable(active))return clear();const b=active.getBoundingClientRect();if(!b.width||!b.height)return clear();const clamp=n=>Math.max(0,Math.min(1,n));const u=clamp((x-b.left)/b.width),v=clamp((y-b.top)/b.height);const values=[`${u*100}%`,`${v*100}%`,`${(.5-v)*5}deg`,`${(u-.5)*6}deg`,`${Math.atan2(u-.5,.5-v)*180/Math.PI}deg`];keys.forEach((k,i)=>active.style.setProperty(k,values[i]));}
  function point(e){const el=e.target?.closest?.(selector);if(!['mouse','pen'].includes(e.pointerType)||!usable(el))return clear();if(el!==active){clear();active=el;el.setAttribute('data-mg-pointed','');}x=e.clientX;y=e.clientY;if(!frame)frame=win.requestAnimationFrame(render);}
  root.addEventListener('pointermove',point,opts);root.addEventListener('pointerover',point,opts);
  root.addEventListener('pointerout',e=>{if(active&&!(e.relatedTarget instanceof win.Node&&active.contains(e.relatedTarget)))clear()},opts);
  root.addEventListener('pointercancel',clear,opts);win.addEventListener('blur',clear,opts);doc.addEventListener('visibilitychange',clear,opts);
  fine.addEventListener('change',clear,opts);limited.addEventListener('change',clear,opts);
  const observer=new win.MutationObserver(()=>{if(active&&!usable(active))clear()});
  observer.observe(root,{subtree:true,childList:true,attributes:true,attributeFilter:['disabled','aria-disabled','inert','data-mg-mode','data-mg-motion','data-mg-root','data-mg-control']});
  const disposer=()=>{if(mounted.get(root)!==disposer)return;ctl.abort();observer.disconnect();clear();mounted.delete(root);};
  mounted.set(root,disposer);return disposer;
}
