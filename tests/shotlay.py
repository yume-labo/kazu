import sys, pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent; OUT=D/'shots'; tagn=sys.argv[1]
sizes=[(1280,800),(1024,768)]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in sizes:
        pg=br.new_page(viewport={'width':w,'height':h})
        pg.route('**/fonts.g*/**',lambda r:r.abort())
        pg.add_init_script("addEventListener('DOMContentLoaded',()=>{speechSynthesis.speak=u=>{}})")
        pg.goto((D.parent/'index.html').as_uri(),wait_until='domcontentloaded');pg.wait_for_timeout(700)
        for k in range(7):
            pg.evaluate("window.__okashi.ck.go('home')");pg.wait_for_timeout(250)
            pg.click(f'[data-ckgo="{k}"]');pg.wait_for_timeout(500)
            if k==3: pg.wait_for_timeout(2500); pg.screenshot(path=str(OUT/f'{tagn}_{w}_c4_lesson.png'))
            g=0
            while pg.evaluate("window.__okashi.ck.CKDBG.get().phase")=='lesson' and g<8:
                pg.click('#lsNext');pg.wait_for_timeout(250);g+=1
            pg.wait_for_timeout(900)
            pg.screenshot(path=str(OUT/f'{tagn}_{w}_c{k+1}.png'))
        pg.close()
