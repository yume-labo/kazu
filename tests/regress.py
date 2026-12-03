import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent;errs=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=br.new_page(viewport={'width':1280,'height':900})
    pg.route('**/fonts.g*/**',lambda r:r.abort())
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto((D.parent/'index.html').as_uri(),wait_until='domcontentloaded');pg.wait_for_timeout(600)
    # 1 10を つくろう
    pg.evaluate("window.__okashi.ck.go('s1')");pg.wait_for_timeout(400)
    for _ in range(14):
        if pg.locator('.result').count():break
        n=int(pg.locator('#feq .n').first.inner_text());pg.keyboard.type(str(10-n));pg.wait_for_timeout(1200)
    print('s1 result:',pg.locator('.result').count()>0)
    # 3 はやわざ たしざん
    pg.evaluate("window.__okashi.ck.go('s3')");pg.wait_for_timeout(300)
    pg.click('[data-mode="add"]');pg.wait_for_timeout(400)
    for _ in range(14):
        if pg.locator('.result').count():break
        ns=pg.locator('#feq .n').all_inner_texts();pg.keyboard.type(str(int(ns[0])+int(ns[1])));pg.wait_for_timeout(1100)
    print('s3 result:',pg.locator('.result').count()>0)
    # 2 さくらんぼ（はこ）の 1もんめ が うごくか
    pg.evaluate("window.__okashi.ck.go('guided',{op:'+',box:true})");pg.wait_for_timeout(1500)
    print('guided stage ok:',pg.locator('.sg').count()>0)
    # とけい：やじるしキーで はりを うごかす ／ おはなしボタン
    pg.evaluate("window.__okashi.S.clock={c4:{n:1,best:5,base:10}}")
    pg.evaluate("window.__okashi.ck.go('ckplay',{k:3})");pg.wait_for_timeout(500)
    g=lambda:pg.evaluate("(()=>{const g=window.__okashi.ck.CKDBG.get();return {ph:g.phase,i:g.i,kind:g.q&&g.q.kind,t:g.ctx&&g.ctx.ck[0]?g.ctx.ck[0].get():null,tg:g.q&&g.q.target}})()")
    print('starts without lesson:',g()['ph'])
    pg.evaluate("(()=>{const g=window.__okashi.ck.CKDBG.get();g.queue.splice(g.i,1,...g.queue.filter(q=>q.kind==='set').slice(0,1));})()")
    pg.click('#lsBtn');pg.wait_for_timeout(300);print('lesson via button:',g()['ph'])
    pg.click('#lsSkip');pg.wait_for_timeout(300)
    s=g();print('after skip:',s)
    t=s['t'];tg=s['tg']%720
    dm=((tg%60-t%60+30)%60)-30
    for _ in range(abs(dm)//5):pg.keyboard.press('ArrowRight' if dm>0 else 'ArrowLeft');pg.wait_for_timeout(30)
    t=g()['t'];dh=round(((tg-t+360)%720-360)/60)
    for _ in range(abs(dh)):pg.keyboard.press('ArrowUp' if dh>0 else 'ArrowDown');pg.wait_for_timeout(30)
    print('arrow result',g()['t'],'target',tg)
    pg.keyboard.press('Enter');pg.wait_for_timeout(500);print('after enter:',g()['ph'])
    pg.set_viewport_size({'width':1280,'height':900})
    pg.evaluate("window.__okashi.ck.go('ckplay',{k:6})");pg.wait_for_timeout(600);pg.screenshot(path='shots/r_c7.png')
    pg.evaluate("window.__okashi.ck.go('ckplay',{k:4})");pg.wait_for_timeout(600)
    pg.evaluate("(()=>{const g=window.__okashi.ck.CKDBG.get();})()")
    pg.screenshot(path='shots/r_c5.png')
    pg.evaluate("window.__okashi.ck.go('home')");pg.wait_for_timeout(400);pg.screenshot(path='shots/r_home.png',full_page=True)
    pg.click('#parentBtn');pg.wait_for_timeout(300);pg.screenshot(path='shots/r_parent.png',full_page=True)
    br.close()
print('ERRORS',errs)
