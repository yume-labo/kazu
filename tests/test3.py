import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent;errs=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=br.new_page(viewport={'width':1280,'height':900})
    pg.route('**/fonts.g*/**',lambda r:r.abort())
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.install()
    pg.goto((D.parent/'index.html').as_uri(),wait_until='domcontentloaded');pg.clock.run_for(800)
    pg.screenshot(path='shots/e_home.png',full_page=True)
    combos=[('pic','add','10'),('pic','sub','20'),('num','mix','all'),('fpic','sub','all'),('fnum','add','20'),('fpic','add','20')]
    for m,op,rg in combos:
        pg.evaluate("window.__okashi.ck.go('home')");pg.clock.run_for(300)
        pg.click(f'[data-ego="{m}"]');pg.clock.run_for(300)
        pg.click(f'#eSeg [data-r="{rg}"]');pg.clock.run_for(300)
        if m=='pic' and op=='add':pg.screenshot(path='shots/e_menu.png')
        pg.click(f'.choice[data-op="{op}"]');pg.clock.run_for(400)
        pg.screenshot(path=f'shots/e_{m}_{op}_{rg}.png')
        bad=[]
        for k in range(12):
            if pg.locator('.result').count():break
            ns=pg.locator('#feq .n').all_inner_texts();o=pg.locator('#feq .opr').first.inner_text()
            a,b=int(ns[0]),int(ns[1])
            if rg=='10' and (a>10 or (o=='+' and a+b>10)):bad.append((a,o,b))
            if rg=='20' and a<10:bad.append((a,o,b))
            if o=='+' and a%10+b>9 and a>=10:bad.append((a,o,b))
            if o!='+' and (a>10 and b>a%10 or a-b<1):bad.append((a,o,b))
            ans=a+b if o=='+' else a-b
            if k==2:
                pg.keyboard.type(str((ans+1)%10 or 3).rjust(len(str(ans)),'1')[:len(str(ans))]);pg.clock.run_for(900)
                pg.screenshot(path=f'shots/e_ex_{m}_{op}.png');pg.keyboard.press('Enter');pg.clock.run_for(400);continue
            pg.keyboard.type(str(ans));pg.clock.run_for(1200)
        print(m,op,rg,'result',pg.locator('.result').count()>0,'bad',bad,'stamp',pg.locator('.res-stamp').count())
        pg.clock.run_for(4000)
        if pg.locator('#celebrate:not([hidden])').count():pg.click('#celKeep')
    pg.screenshot(path='shots/e_result.png',full_page=True)
    br.close()
print('ERRORS',errs)
