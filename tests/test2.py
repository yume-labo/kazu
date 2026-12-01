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
    # --- はやわざ はこと さくらんぼ
    pg.evaluate("window.__okashi.ck.go('s3')");pg.clock.run_for(300)
    pg.screenshot(path='shots/n_s3menu.png',full_page=True)
    pg.click('.aid-row [data-mode="mix"]');pg.clock.run_for(400)
    pg.screenshot(path='shots/n_aid1.png')
    for k in range(14):
        if pg.locator('.result').count():break
        ns=pg.locator('#feq > .eq > .term > .n').all_inner_texts()
        a,b=int(ns[0]),int(ns[1]);op=pg.locator('#feq .opr').first.inner_text()
        ans=a+b if op=='+' else a-b
        if k==3: pg.screenshot(path='shots/n_aid_sub.png') if op!='+' else None
        pg.keyboard.type(str(ans));pg.clock.run_for(1200)
    print('aid result:',pg.locator('.result').count()>0, pg.locator('.res-btns, .nc-row').first.inner_text()[:60].replace('\n',' '))
    print('mastery facts recorded fast?', pg.evaluate("Object.values(window.__okashi.S.facts).reduce((s,r)=>s+r.fast,0)"))
    # --- タイマー
    pg.evaluate("window.__okashi.ck.go('home')");pg.clock.run_for(300)
    pg.click('#tmSeg [data-min="5"]');pg.click('#tmTm');pg.clock.run_for(2000)
    print('timer shown:',pg.locator('#tmVal').inner_text())
    pg.click('[data-ckgo="0"]');pg.clock.run_for(500)
    print('timer hidden in play:',pg.locator('#tmPanel').count()==0)
    pg.clock.run_for(5*60*1000)
    print('alert:',pg.locator('.tm-alert').count()>0)
    pg.screenshot(path='shots/n_alert.png')
    pg.click('#tmOk');pg.clock.run_for(300)
    # --- ストップウォッチ
    pg.evaluate("window.__okashi.ck.go('home')");pg.clock.run_for(300)
    pg.click('#tmSw');pg.clock.run_for(65000)
    print('sw:',pg.locator('#tmVal').inner_text().replace('\n',''))
    pg.screenshot(path='shots/n_home_sw.png',full_page=True)
    pg.click('#tmStop');pg.clock.run_for(300)
    print('sw last:',pg.locator('#tmPanel').inner_text()[:80].replace('\n',' '))
    # --- はりを えらんで やじるしキー（4 なんじ なんぷん の はりを うごかす もんだい）
    pg.evaluate("window.__okashi.S.clock={c4:{n:1,best:5,base:10}}")
    pg.evaluate("window.__okashi.ck.go('ckplay',{k:3})");pg.clock.run_for(500)
    pg.evaluate("(()=>{const g=window.__okashi.ck.CKDBG.get();g.queue.splice(0,1,g.queue.find(q=>q.kind==='set'));})()")
    pg.click('#lsBtn');pg.clock.run_for(200);pg.click('#lsSkip');pg.clock.run_for(400)
    g=lambda:pg.evaluate("(()=>{const g=window.__okashi.ck.CKDBG.get();return {ph:g.phase,t:g.ctx.ck[0].get(),tg:g.q.target,sel:g.ctx.ck[0].sel}})()")
    s=g();print('start',s)
    # クリックで みじかい はりを えらぶ（はりの ちかくを クリック、うごかない ことも かくにん）
    b=pg.locator('#card .ck svg').bounding_box();sc=b['width']/280
    import math
    a=math.radians(s['t']/2);x=b['x']+(140+30*math.sin(a))*sc;y=b['y']+(140-30*math.cos(a))*sc
    pg.mouse.click(x,y);pg.clock.run_for(100)
    s2=g();print('after click short:',s2['sel'],'t unchanged:',s2['t']==s['t'])
    tg=s['tg']%720
    dh=round(((tg-s2['t']+360)%720-360)/60)
    for _ in range(abs(dh)):pg.keyboard.press('ArrowRight' if dh>0 else 'ArrowLeft')
    pg.click('.ckp-l');pg.clock.run_for(100)
    t=g()['t'];dm=((tg%60-t%60+30)%60)-30
    for _ in range(abs(dm)//5):pg.keyboard.press('ArrowRight' if dm>0 else 'ArrowLeft')
    pg.screenshot(path='shots/n_set.png')
    s3=g();print('final',s3['t'],'target',tg,'sel',s3['sel'])
    pg.keyboard.press('Enter');pg.clock.run_for(300);print('phase',g()['ph'])
    br.close()
print('ERRORS',errs)
