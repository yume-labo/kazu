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
    pg.screenshot(path='shots/ik_home.png',full_page=True)
    for kind in ('to','wa','mix'):
        pg.evaluate("window.__okashi.ck.go('home')");pg.clock.run_for(300)
        pg.click('[data-go="ik"]');pg.clock.run_for(300)
        pg.click(f'.choice[data-k="{kind}"]');pg.clock.run_for(400)
        forms=set();bad=[]
        for k in range(12):
            if pg.locator('.result').count():break
            txt=pg.locator('#feq .eq').inner_text().replace('\n',' ')
            ns=[int(x) for x in re.findall(r'\d+',txt)]
            if 'で' in txt: a,n=ns;forms.add('to')
            else: n,a=ns;forms.add('wa')
            if n>9 or a>=n: bad.append(txt)
            hid=pg.locator('.ik-hide').count()
            if hid!=n-a: bad.append(('hid',txt,hid))
            if k==0: pg.screenshot(path=f'shots/ik_{kind}.png')
            if k==2:
                pg.keyboard.type(str((n-a)%9+1 if (n-a)%9+1!=n-a else 9));pg.clock.run_for(900)
                pg.screenshot(path=f'shots/ik_ex_{kind}.png');pg.keyboard.press('Enter');pg.clock.run_for(400);continue
            pg.keyboard.type(str(n-a));pg.clock.run_for(1200)
        print(kind,'result',pg.locator('.result').count()>0,'forms',forms,'bad',bad,'sticker',pg.locator('.res-sign .sticker').inner_text())
        pg.clock.run_for(4000)
        if pg.locator('#celebrate:not([hidden])').count():pg.click('#celKeep')
    for scr,exp in (('s2','3'),('s3','4'),('s4','5')):
        pg.evaluate(f"window.__okashi.ck.go('{scr}')");pg.clock.run_for(200)
        print(scr,'tag',pg.locator('.tag .sticker').first.inner_text(),'expect',exp)
    br.close()
print('ERRORS',errs)
