import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=br.new_page()
    pg.route('**/fonts.g*/**',lambda r:r.abort())
    pg.add_init_script("window.__said=[];")
    pg.goto((D.parent/'index.html').as_uri(),wait_until='domcontentloaded');pg.wait_for_timeout(800)
    pg.evaluate("()=>{speechSynthesis.speak=u=>{window.__said.push(u.text)}}")
    pg.evaluate("window.__okashi.ck.go('guided',{op:'+',box:true})");pg.wait_for_timeout(1500)
    pg.evaluate("window.__okashi.ck.go('guided',{op:'-',box:true})");pg.wait_for_timeout(1200)
    pg.keyboard.type('3');pg.wait_for_timeout(2500)
    for t in pg.evaluate('window.__said'):print(t)
    br.close()
