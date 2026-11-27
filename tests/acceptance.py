"""Reusable Playwright acceptance harness; local synthetic page, no external services."""
import os, json, pathlib, sys
from playwright.sync_api import sync_playwright, expect
ROOT=pathlib.Path(__file__).resolve().parents[1]
HTML=(ROOT/'playground/index.html').read_text()
def load(page):
    page.goto('about:blank');page.set_content(HTML);expect(page.locator('#result-count')).to_have_text('3 records')
CSS=(ROOT/'skills/macos-glass-ui/assets/glass.css').read_text()
JS=(ROOT/'skills/macos-glass-ui/assets/glass.mjs').read_text()
SIZES=[(320,640),(390,844),(430,932),(640,360),(844,390),(700,900),(701,900),(768,1024),(1024,768),(1280,720),(1440,900),(1920,1080),(2560,1440)]
results=[]
def record(engine,name,fn):
    try: fn(); status='PASS'; detail=''
    except Exception as exc: status='FAIL'; detail=str(exc)[:500]
    results.append(dict(engine=engine,test=name,status=status,detail=detail)); print(f'{engine}: {status} {name} {detail}',flush=True)
def no_overflow(page):
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'), 'global horizontal overflow'
def target(page,loc):
    b=loc.bounding_box(); assert b and b['width']>=44 and b['height']>=44, f'undersized target {b}'
    return b
def run(browser,engine):
    context=browser.new_context(viewport={'width':1440,'height':900},color_scheme='light'); page=context.new_page(); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
    def reset(w=1440,h=900):
        page.emulate_media(color_scheme='light',reduced_motion='no-preference',forced_colors='none',contrast='no-preference');page.set_viewport_size({'width':w,'height':h});load(page)
    def screen(w,h):
        reset(w,h);no_overflow(page)
        buttons=page.locator('[data-mg-root] button:visible').all();assert len(buttons)>4
        for loc in buttons:target(page,loc)
        # first material control is visible without scrolling (landscape included)
        b=page.locator('#materials button').first.bounding_box();assert b and b['y']+b['height']<=h+1, f'first material action below viewport: {b}'
    for w,h in SIZES:record(engine,f'viewport {w}x{h}',lambda w=w,h=h:screen(w,h))
    def fixed_click():
        reset(390,844);loc=page.locator('[data-plus=r1]');loc.scroll_into_view_if_needed();b=target(page,loc);x=b['x']+b['width']/2;y=b['y']+b['height']/2
        for i in range(1,13):
            page.mouse.click(x,y);expect(page.locator('[data-count=r1]')).to_have_text(str(i));n=loc.bounding_box();assert all(abs(n[k]-b[k])<=1 for k in ['x','y','width','height']), (b,n)
    record(engine,'fixed mouse 0→12 incl. 9→10',fixed_click)
    def touch():
        ctx=browser.new_context(viewport={'width':320,'height':640},has_touch=True);p=ctx.new_page()
        try:
            load(p);loc=p.locator('[data-plus=r1]');loc.scroll_into_view_if_needed();b=target(p,loc);x=b['x']+b['width']/2;y=b['y']+b['height']/2
            for i in range(1,13):
                p.touchscreen.tap(x,y);expect(p.locator('[data-count=r1]')).to_have_text(str(i));n=loc.bounding_box();assert all(abs(n[k]-b[k])<=1 for k in ['x','y','width','height']), (b,n)
        finally:ctx.close()
    record(engine,'fixed touch 0→12 incl. 9→10',touch)
    def keyboard():
        reset(390,844);menu=page.locator('#menu');menu.focus();page.keyboard.press('Enter');expect(page.locator('#directory')).to_be_visible();page.keyboard.press('Escape');expect(page.locator('#directory')).to_be_hidden();expect(menu).to_be_focused();page.locator('#query').focus();page.keyboard.type('Typography');page.keyboard.press('Enter');expect(page.locator('#result-count')).to_have_text('1 records');loc=page.locator('[data-read=r3]');loc.focus();page.keyboard.press('Enter');expect(page.locator('#reader-title')).to_be_focused();page.keyboard.press('Escape');expect(loc).to_be_focused();expect(page.locator('#query')).to_have_value('Typography')
    record(engine,'keyboard drawer + query/read/return',keyboard)
    def resize():
        reset();page.locator('#query').fill('Material');page.locator('#query').press('Enter');page.locator('[data-plus=r1]').click();page.set_viewport_size({'width':390,'height':844});no_overflow(page);expect(page.locator('#query')).to_have_value('Material');expect(page.locator('[data-count=r1]')).to_have_text('1');page.set_viewport_size({'width':844,'height':390});no_overflow(page);expect(page.locator('[data-count=r1]')).to_have_text('1')
    record(engine,'resize preserves query and state',resize)
    def solid():
        reset();loc=page.locator('#optical');cap=page.evaluate("CSS.supports('backdrop-filter','blur(1px)')||CSS.supports('-webkit-backdrop-filter','blur(1px)')");
        if cap: assert 'blur' in loc.evaluate('e=>getComputedStyle(e).backdropFilter||getComputedStyle(e).webkitBackdropFilter')
        page.locator('#solid').click();assert loc.evaluate("e=>{const s=getComputedStyle(e),c=document.createElement('canvas');c.width=c.height=1;const x=c.getContext('2d');x.fillStyle=s.backgroundColor;x.fillRect(0,0,1,1);return x.getImageData(0,0,1,1).data[3]===255&&(s.backdropFilter||s.webkitBackdropFilter)==='none'&&getComputedStyle(e,'::before').display==='none'}")
        page.locator('#theme').select_option('dark');assert loc.evaluate("e=>getComputedStyle(e).color") != 'rgb(32, 33, 39)'
    record(engine,'manual solid overrides slider; dark mode',solid)
    def motion():
        reset();page.emulate_media(reduced_motion='reduce');loc=page.locator('#optical');loc.hover();loc.click();assert loc.evaluate("e=>getComputedStyle(e,'::before').animationName==='none'&&getComputedStyle(e,'::before').transform==='none'&&!e.hasAttribute('data-mg-pointed')")
    record(engine,'reduced motion disables optics motion',motion)
    def optical():
        reset();loc=page.locator('#optical');loc.scroll_into_view_if_needed();b=loc.bounding_box();page.mouse.move(b['x']+10,b['y']+10);expect(loc).to_have_attribute('data-mg-pointed','');page.wait_for_function("document.querySelector('#optical').style.getPropertyValue('--mg-x')!==''");x=loc.evaluate("e=>parseFloat(e.style.getPropertyValue('--mg-x'))");page.mouse.move(b['x']+b['width']-10,b['y']+10);page.wait_for_function("x=>parseFloat(document.querySelector('#optical').style.getPropertyValue('--mg-x'))>x+10",arg=x);assert loc.bounding_box()==b;page.mouse.move(1,1);expect(loc).not_to_have_attribute('data-mg-pointed','')
    record(engine,'pointer tracks optical layer not hit geometry',optical)
    def zoom():
        reset(390,844);page.evaluate("document.documentElement.style.fontSize='200%'");no_overflow(page);expect(page.locator('#query')).to_be_visible();expect(page.locator('#menu')).to_be_visible()
    record(engine,'200% root-font stress (not browser zoom)',zoom)
    def contrast():
        reset();page.emulate_media(forced_colors='active');loc=page.locator('#optical');loc.focus();assert loc.evaluate("e=>getComputedStyle(e).outlineStyle!=='none' && (getComputedStyle(e).backdropFilter||getComputedStyle(e).webkitBackdropFilter)==='none'")
    record(engine,'forced colors focus and solid',contrast)
    def isolated():
        page.emulate_media(color_scheme='light',reduced_motion='no-preference',forced_colors='none',contrast='no-preference');page.goto('about:blank');page.set_content('<button id="host">Host</button><div id="outer" data-mg-root data-mg-mode="solid"><button id="o" data-mg-control="regular">Outer</button><div id="inner" data-mg-root><button id="i" data-mg-control="regular">Inner</button></div></div>');host=page.locator('#host');read="e=>[getComputedStyle(e).borderRadius,getComputedStyle(e).backgroundColor,getComputedStyle(e).fontFamily,e.getBoundingClientRect().width]";before=host.evaluate(read);page.add_style_tag(content=CSS);assert host.evaluate(read)==before;assert page.locator('#o').evaluate('e=>getComputedStyle(e).backdropFilter')=='none';assert 'blur' in page.locator('#i').evaluate('e=>getComputedStyle(e).backdropFilter');page.evaluate('(source)=>{const script=document.createElement("script");script.type="module";script.textContent=source+"\\nwindow.mountGlass=mountGlass;";document.head.append(script)}',JS);page.wait_for_function('typeof window.mountGlass==="function"');assert page.evaluate('()=>{const r=document.querySelector("#inner");const a=mountGlass(r);const b=mountGlass(r);if(a!==b)return false;a();a();const c=mountGlass(r);const ok=c!==a;c();return ok}')
    record(engine,'CSS isolation, nested roots, idempotent cleanup',isolated)
    record(engine,'no uncaught page errors',lambda: (_ for _ in ()).throw(AssertionError(errors)) if errors else None)
    context.close()
if __name__=='__main__':
    with sync_playwright() as p:
        for engine in os.getenv('MG_ENGINES','chromium,firefox,webkit').split(','):
            try:
                kind=getattr(p,engine);kw={'headless':True};exe=os.getenv('MG_CHROMIUM_EXECUTABLE') if engine=='chromium' else None
                if exe:kw.update(executable_path=exe,args=['--no-sandbox'])
                with kind.launch(**kw) as browser:run(browser,engine)
            except Exception as exc:results.append(dict(engine=engine,test='engine launch/run',status='UNRUN',detail=str(exc)[:500]));print(f'{engine}: UNRUN {exc}',flush=True)
    path=ROOT/'test-results.json';path.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n');print({s:sum(r['status']==s for r in results) for s in ['PASS','FAIL','UNRUN']});sys.exit(1 if any(r['status']!='PASS' for r in results) else 0)
