import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in [(1640,840),(1280,800),(1024,768)]:
        pg=br.new_page(viewport={'width':w,'height':h});pg.route('**/fonts.g*/**',lambda r:r.abort())
        pg.add_init_script("addEventListener('DOMContentLoaded',()=>{speechSynthesis.speak=u=>{}})")
        pg.goto((D.parent/'index.html').as_uri());pg.wait_for_timeout(600)
        for k in (0,3,5):
            pg.evaluate("window.__okashi.ck.go('home')");pg.wait_for_timeout(200);pg.click(f'[data-ckgo="{k}"]');pg.wait_for_timeout(400)
            g=0
            while pg.evaluate("window.__okashi.ck.CKDBG.get().phase")=='lesson' and g<8: pg.click('#lsNext');pg.wait_for_timeout(200);g+=1
            pg.wait_for_timeout(700);pg.screenshot(path=str(D/'shots'/f'w_{w}_c{k+1}.png'))
        pg.close()
