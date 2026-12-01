import json, math, sys, time, pathlib
from playwright.sync_api import sync_playwright

D = pathlib.Path(__file__).parent
OUT = D / 'shots'; OUT.mkdir(exist_ok=True)
errors = []

def st(pg):
    return pg.evaluate("""()=>{const g=window.__okashi.ck.CKDBG.get&&window.__okashi.ck.CKDBG.get();if(!g)return null;const q=g.q;
      return {phase:g.phase,i:g.i,n:g.queue.length,q:q?{kind:q.kind,fields:q.fields,target:q.target,check:q.check,drag:q.drag,correct:q.correct,n:q.n||(q.options||[]).length,prompt:q.prompt}:null,
      t:g.ctx&&g.ctx.ck[0]?g.ctx.ck[0].get():null}}""")

def scr(pg, svg_sel, x, y):
    b = pg.locator(svg_sel).first.bounding_box()
    s = b['width'] / 260
    return b['x'] + (130 + x) * s, b['y'] + (130 + y) * s

def pt(a_deg, r):
    a = math.radians(a_deg)
    return r * math.sin(a), -r * math.cos(a)

def drag_hand(pg, hand, a_from, a_to):
    r = 78 if hand == 'long' else 40
    sel = '#card .ck svg'
    x, y = scr(pg, sel, *pt(a_from, r))
    pg.mouse.move(x, y); pg.mouse.down()
    d = ((a_to - a_from + 180) % 360) - 180
    steps = max(4, int(abs(d) / 3))
    for k in range(1, steps + 1):
        x, y = scr(pg, sel, *pt(a_from + d * k / steps, r))
        pg.mouse.move(x, y)
    pg.mouse.up()

def solve_set(pg, s, wrong=False):
    q = s['q']; tg = q['target'] % 720; t = s['t']; dr = q['drag']
    if wrong:
        # わざと ずらす
        tg = (tg + (5 if dr.get('long') else 60)) % 720
    tm = tg % 60
    if dr.get('long'):
        drag_hand(pg, 'long', (t % 60) * 6, tm * 6)
        pg.wait_for_timeout(120)
        t = st(pg)['t']
    if dr.get('short') and q['check'] == 'full':
        drag_hand(pg, 'short', t / 2, tg / 2)
        pg.wait_for_timeout(120)
    now = st(pg)['t']
    ok = (now % 60 == tm) if q['check'] == 'min' else (now == tg)
    if not ok and not wrong:
        errors.append(f"drag mismatch now={now} target={tg} drag={dr}")
    pg.keyboard.press('Enter')

def answer(pg, s, mode):
    q = s['q']
    if q['kind'] == 'read':
        for f in q['fields']:
            ans = str(f['ans'])
            if mode == 'wrong2':
                bad = str((f['ans'] + 1) % 10 or 2).rjust(len(ans), '1')[:len(ans)]
                for _ in range(2):
                    pg.keyboard.type(bad); pg.wait_for_timeout(700)
                pg.wait_for_timeout(900)
                continue
            if mode == 'wrong1':
                bad = str((f['ans'] + 1) % 10 or 2).rjust(len(ans), '1')[:len(ans)]
                pg.keyboard.type(bad); pg.wait_for_timeout(700)
            pg.keyboard.type(ans); pg.wait_for_timeout(500)
    elif q['kind'] == 'set':
        if mode == 'wrong2':
            solve_set(pg, s, True); pg.wait_for_timeout(500)
            s2 = st(pg); solve_set(pg, s2, True); pg.wait_for_timeout(1800)
        elif mode == 'wrong1':
            solve_set(pg, s, True); pg.wait_for_timeout(500)
            solve_set(pg, st(pg))
        else:
            solve_set(pg, s)
    else:
        n = q['n']; c = q['correct']
        wrongs = [j for j in range(n) if j != c]
        if mode in ('wrong1', 'wrong2'):
            pg.keyboard.press(str(wrongs[0] + 1)); pg.wait_for_timeout(500)
        if mode == 'wrong2' and len(wrongs) > 1:
            pg.keyboard.press(str(wrongs[1] + 1)); pg.wait_for_timeout(900)
        elif mode == 'wrong2':
            pg.keyboard.press(str(c + 1))  # 2たくは のこりが せいかい
        else:
            pg.keyboard.press(str(c + 1))

with sync_playwright() as p:
    br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
    pg = br.new_page(viewport={'width': 1280, 'height': 900})
    pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
    pg.route('**/fonts.gstatic.com/**', lambda r: r.abort())
    pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: m.type == 'error' and errors.append('console: ' + m.text))
    pg.add_init_script("window.__said=[];addEventListener('DOMContentLoaded',()=>{speechSynthesis.speak=u=>{window.__said.push(u.text)}})")
    pg.goto((D.parent / 'index.html').as_uri(), wait_until='domcontentloaded')
    pg.wait_for_timeout(800)
    pg.screenshot(path=str(OUT / 'home.png'), full_page=True)
    total0 = pg.evaluate('window.__okashi.S.shop.total')
    stages = range(7) if len(sys.argv) < 2 else [int(a) for a in sys.argv[1:]]
    for k in stages:
        pg.evaluate("window.__okashi.ck.go('home')")
        pg.wait_for_timeout(300)
        pg.click(f'[data-ckgo="{k}"]')
        pg.wait_for_timeout(600)
        s = st(pg)
        assert s['phase'] == 'lesson', s
        # おはなし
        sl = 0
        while st(pg)['phase'] == 'lesson':
            pg.wait_for_timeout(2600 if sl < 3 else 600)
            pg.screenshot(path=str(OUT / f'c{k+1}_lesson{sl+1}.png'))
            pg.click('#lsNext'); sl += 1
            pg.wait_for_timeout(300)
            if sl > 6: errors.append('lesson loop'); break
        print(f'stage {k+1}: lesson slides {sl}')
        guard = 0; qn = 0
        while True:
            guard += 1
            if guard > 200: errors.append(f'stage {k+1} stuck'); break
            if pg.locator('.ckres').count():
                break
            s = st(pg)
            if s['phase'] == 'q':
                mode = 'wrong2' if qn == 2 else 'wrong1' if qn == 4 else 'ok'
                if qn < 2 or qn == 2:
                    pg.screenshot(path=str(OUT / f'c{k+1}_q{qn+1}.png'))
                answer(pg, s, mode)
                qn += 1
                pg.wait_for_timeout(400)
                s2 = st(pg)
                if mode == 'wrong2':
                    pg.wait_for_timeout(800)
                    pg.screenshot(path=str(OUT / f'c{k+1}_explain.png'))
                    if st(pg)['phase'] != 'done':
                        errors.append(f'stage {k+1} q{qn}: expected reveal, phase={st(pg)["phase"]}')
                    pg.keyboard.press('Enter')
                else:
                    pg.wait_for_timeout(1700)
            elif s['phase'] == 'done':
                pg.wait_for_timeout(500)
                if st(pg)['phase'] == 'done':
                    pg.keyboard.press('Enter')
            else:
                pg.wait_for_timeout(300)
        pg.wait_for_timeout(1200)
        pg.screenshot(path=str(OUT / f'c{k+1}_result.png'), full_page=True)
        rec = pg.evaluate(f"window.__okashi.S.clock['c{k+1}']")
        print(f'stage {k+1}: answered {qn}, record {rec}')
        # ごほうびの アニメが おわるまで まつ
        pg.wait_for_timeout(2500)
        if pg.locator('#celebrate:not([hidden])').count():
            pg.screenshot(path=str(OUT / f'c{k+1}_unlock.png'))
            pg.click('#celKeep')
    total1 = pg.evaluate('window.__okashi.S.shop.total')
    print('sweets', total0, '->', total1)
    saved = pg.evaluate("JSON.parse(localStorage.getItem('okashibako-10-v1')).clock")
    print('saved clock', json.dumps(saved, ensure_ascii=False))
    pg.evaluate("window.__okashi.ck.go('home')"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'home_after.png'), full_page=True)
    pg.evaluate("window.__okashi.ck.go('rec')"); pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / 'rec.png'), full_page=True)
    open('said.txt','w').write('\n'.join(dict.fromkeys(pg.evaluate('window.__said'))))
    br.close()
print('ERRORS:', len(errors))
for e in errors[:40]: print(' ', e)
