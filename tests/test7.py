import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent;errs=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=br.new_page(viewport={'width':1280,'height':900})
    pg.route('**/fonts.g*/**',lambda r:r.abort())
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script("window.__said=[];window.speechSynthesis={cancel(){},speak(u){window.__said.push(u.text)}};window.SpeechSynthesisUtterance=function(t){this.text=t};")
    pg.clock.install()
    pg.goto((D.parent/'index.html').as_uri(),wait_until='domcontentloaded');pg.clock.run_for(800)
    for op,keys in (('+',None),('-',None)):
        pg.evaluate(f"window.__okashi.ck.go('guided',{{op:'{op}',box:true}})");pg.clock.run_for(900)
        for _ in range(3):
            pg.clock.run_for(300)
            b=pg.locator('#bubble').inner_text().replace('\n',' ');print(op,'BUBBLE:',b)
            st=pg.evaluate("(()=>{const s=document.querySelector('.slot.active,.cherry.active');return s?s.dataset.slot:null})()")
            # こたえを みつける：まちがえて 2かい いれて こたえを だす
            pg.keyboard.type('0');pg.clock.run_for(800);pg.keyboard.type('0');pg.clock.run_for(4000)
    print('SAID:',[t for t in pg.evaluate('window.__said') if 'はこめ' in t][:3])
    br.close()
print('ERRORS',errs)
