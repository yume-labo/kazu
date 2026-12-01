import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent;errs=[]
def isC(x,o,y): return (x%10+y>=10 and x+y!=10) if o=='+' else (x>10 and x%10<y)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=br.new_page(viewport={'width':1280,'height':900})
    pg.route('**/fonts.g*/**',lambda r:r.abort())
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.install()
    pg.goto((D.parent/'index.html').as_uri(),wait_until='domcontentloaded');pg.clock.run_for(800)
    for carry in ('0','1'):
      for mode in ('step','once'):
        for op in ('add','sub','mix'):
          pg.evaluate("window.__okashi.ck.go('home')");pg.clock.run_for(300)
          pg.click(f'[data-t3="{carry}"]');pg.clock.run_for(300)
          if carry=='1' and mode=='step' and op=='add':pg.screenshot(path='shots/t3_menu.png')
          pg.click(f'.choice[data-mode="{mode}"][data-op="{op}"]');pg.clock.run_for(400)
          bad=[];n=0
          for k in range(25):
            if pg.locator('.result').count():break
            toks=pg.locator('#feq .eq > .n, #feq .eq > .opr').all_inner_texts()
            nums=[int(t) for t in toks if t.strip().isdigit()];ops=[('+' if t=='+' else '-') for t in toks if t in ('+','−')]
            v=nums[0]
            for o,y in zip(ops,nums[1:]):v=v+y if o=='+' else v-y
            if mode=='once':
              a,b,c=nums;r1=a+b if ops[0]=='+' else a-b
              has=isC(a,ops[0],b) or isC(r1,ops[1],c)
              if has!=(carry=='1') or v<1 or v>20 or r1<1: bad.append(toks)
              if op=='add' and ops!=['+','+'] or op=='sub' and ops!=['-','-'] or op=='mix' and ops[0]==ops[1]: bad.append(('op',toks))
            if k==1 and mode=='step' and carry=='1':
              pg.screenshot(path=f'shots/t3_step_{op}.png')
              if pg.locator('#hintBtn').count() and not pg.locator('#hintBtn').is_disabled():
                pg.click('#hintBtn');pg.clock.run_for(200);pg.screenshot(path=f'shots/t3_hint_{op}.png')
            if k==2:
              pg.keyboard.type(str((v+1)%10 or 3).rjust(len(str(v)),'1')[:len(str(v))]);pg.clock.run_for(900)
              if op=='mix':pg.screenshot(path=f'shots/t3_ex_{carry}_{mode}.png')
              pg.keyboard.press('Enter');pg.clock.run_for(400);continue
            pg.keyboard.type(str(v));pg.clock.run_for(1200);n+=1
          print(carry,mode,op,'result',pg.locator('.result').count()>0,'bad',bad[:3])
          pg.clock.run_for(5000)
          if pg.locator('#celebrate:not([hidden])').count():pg.click('#celKeep')
    pg.evaluate("window.__okashi.ck.go('home')");pg.clock.run_for(300);pg.screenshot(path='shots/t3_home.png',full_page=True)
    br.close()
print('ERRORS',errs)
