import pathlib,re
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent;errs=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=br.new_page(viewport={'width':1280,'height':900})
    pg.route('**/fonts.g*/**',lambda r:r.abort())
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.install()
    pg.goto((D.parent/'index.html').as_uri(),wait_until='domcontentloaded');pg.clock.run_for(800)
    for kind in ('to','wa','mix'):
        pg.evaluate("window.__okashi.ck.go('ik')");pg.clock.run_for(300)
        if kind=='to':pg.screenshot(path='shots/ik_menu.png')
        pg.click(f'.choice[data-k="{kind}"][data-np="1"]');pg.clock.run_for(400)
        bad=[];vis=0
        for k in range(12):
            if pg.locator('.result').count():break
            vis+=pg.locator('#card .ik-vis').count()
            txt=pg.locator('#feq .eq').inner_text().replace('\n',' ');ns=[int(x) for x in re.findall(r'\d+',txt)]
            a,n=(ns if 'で' in txt else ns[::-1])
            if k==0:pg.screenshot(path=f'shots/iknp_{kind}.png')
            pg.keyboard.type(str(n-a));pg.clock.run_for(1200)
        print(kind,'result',pg.locator('.result').count()>0,'pictures shown',vis,'next',pg.locator('.nc-row').inner_text().replace('\n',' ')[:70])
        pg.clock.run_for(4000)
        if pg.locator('#celebrate:not([hidden])').count():pg.click('#celKeep')
    br.close()
print('ERRORS',errs)
