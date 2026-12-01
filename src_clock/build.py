import sys, pathlib
D = pathlib.Path(__file__).parent
src = (D / 'orig.html').read_text(encoding='utf-8')
css = (D / 'clock.css').read_text(encoding='utf-8')
js = (D / 'clock.js').read_text(encoding='utf-8')

def rep(s, old, new):
    n = s.count(old)
    if n != 1:
        sys.exit(f'anchor count {n}: {old[:80]!r}')
    return s.replace(old, new)

s = src
# 1. CSS
s = rep(s, '</style>\n</head>', css + '</style>\n</head>')
# 2. save data: clock
s = rep(s, "const S={facts:{},stamps:[],tbest:{},tlog:[],settings:{...DEF},shop:null,updatedAt:0};",
        "const S={facts:{},stamps:[],tbest:{},tlog:[],settings:{...DEF},shop:null,clock:{},updatedAt:0};")
s = rep(s, "  S.tlog=Array.isArray(d.tlog)?d.tlog:[];\n",
        "  S.tlog=Array.isArray(d.tlog)?d.tlog:[];\n  S.clock=d.clock&&typeof d.clock==='object'&&!Array.isArray(d.clock)?d.clock:{};\n")
s = rep(s, "settings:S.settings,shop:S.shop,updatedAt:S.updatedAt}",
        "settings:S.settings,shop:S.shop,clock:S.clock,updatedAt:S.updatedAt}")
s = rep(s, "S.facts={};S.stamps=[];S.tbest={};S.tlog=[];S.shop=freshShop();",
        "S.facts={};S.stamps=[];S.tbest={};S.tlog=[];S.clock={};S.shop=freshShop();")
# 3. sound: tick
s = rep(s, "      case 'stamp':",
        "      case 'tick':noise(t,.018,{freq:3600,q:3,vol:.13});osc(1900,t,.03,{vol:.018});break;\n      case 'stamp':")
# 4. keyboard: arrows
s = rep(s, "  else if((e.code==='KeyH'||e.key==='h'||e.key==='H')&&K.hint){K.hint();}",
        "  else if(K.arrow&&/^Arrow(Left|Right|Up|Down)$/.test(e.key)){e.preventDefault();K.arrow(e.key.slice(5));}\n"
        "  else if((e.code==='KeyH'||e.key==='h'||e.key==='H')&&K.hint){K.hint();}")
# 5. home
s = rep(s, '<h2 class="play-h">どれで あそぶ？</h2>', '<h2 class="play-h">けいさんで あそぶ</h2>')
s = rep(s, "      ${step('s4','4','けいそく','じかんを はかる','ベストを めざそう')}\n    </div>\n",
        "      ${step('s4','4','けいそく','じかんを はかる','ベストを めざそう')}\n    </div>\n    ${ckHomeHTML()}\n")
s = rep(s, "  const nb=$('#nameBtn');if(nb)nb.addEventListener('click',openNameSheet);\n",
        "  const nb=$('#nameBtn');if(nb)nb.addEventListener('click',openNameSheet);\n"
        "  app.querySelectorAll('[data-ckgo]').forEach(b=>b.addEventListener('click',()=>go('ckplay',{k:+b.dataset.ckgo})));\n")
# 6. records + parent
s = rep(s, "    <p class=\"rec-note\">${S.settings.goal}びょう", "    ${ckRecHTML()}\n    <p class=\"rec-note\">${S.settings.goal}びょう")
s = rep(s, "    <h3>おみせの名前</h3>", "    ${ckParentHTML()}\n    <h3>おみせの名前</h3>")
# 7. module + screens
s = rep(s, "/* ---------- records ---------- */", js + "\n/* ---------- records ---------- */")
s = rep(s, "const SCREENS={home,zukan,s1,s2,s3,s4,guided,gresult,sokko,keisoku,kresult,result,rec};",
        "const SCREENS={home,zukan,s1,s2,s3,s4,guided,gresult,sokko,keisoku,kresult,result,rec,ckplay,cresult};")
s = rep(s, "window.__okashi={S,addSweet,SWEETS};", "window.__okashi={S,addSweet,SWEETS,ck:{CSTAGES,CKDBG,go}};")

(D / 'app.html').write_text(s, encoding='utf-8')
print('ok', len(s))
