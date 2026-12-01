import pathlib,json
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent;U=(D.parent/'index.html').as_uri()
data={"v":2,"facts":{"8+5":{"n":5,"ok":4,"streak":2}},"stamps":[],"tbest":{},"tlog":[],"settings":{"goal":3,"sound":True,"voice":True},
 "shop":{"name":"テスト","total":37,"current":"macaron","unlocked":2,"specials":[],"boxes":["macaron","macaron","macaron"]},"clock":{"c1":{"n":1,"best":9,"base":10,"last":"12/1"}},"updatedAt":1}
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    a=br.new_context();pa=a.new_page();pa.route('**/fonts.g*/**',lambda r:r.abort())
    pa.add_init_script("localStorage.setItem('okashibako-10-v1',%r)"%json.dumps(data,ensure_ascii=False))
    pa.goto(U);pa.wait_for_timeout(600);pa.click('#parentBtn');pa.click('#xOut')
    code=pa.input_value('#xText');print('code len',len(code),code[:20]);print(pa.inner_text('#xMsg'))
    pa.screenshot(path=str(D/'shots/xfer_out.png'),full_page=True)
    b=br.new_context();pb=b.new_page();pb.route('**/fonts.g*/**',lambda r:r.abort())
    pb.goto(U);pb.wait_for_timeout(600);pb.click('#parentBtn');pb.fill('#xText','garbage');pb.click('#xIn');print('bad:',pb.inner_text('#xMsg'))
    pb.fill('#xText',code);pb.click('#xIn');print('confirm:',pb.inner_text('#xMsg'));pb.click('#xYes');print('done:',pb.inner_text('#xMsg'))
    got=json.loads(pb.evaluate("localStorage.getItem('okashibako-10-v1')"))
    print('shop',got['shop']['name'],got['shop']['total'],'clock',got['clock'],'facts',got['facts'])
    pb.click('#closeM');pb.wait_for_timeout(400);pb.screenshot(path=str(D/'shots/xfer_home.png'))
    pb.reload();pb.wait_for_timeout(500);print('after reload total',json.loads(pb.evaluate("localStorage.getItem('okashibako-10-v1')"))['shop']['total'])
