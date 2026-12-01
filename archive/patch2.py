import sys
s=open('live.html',encoding='utf-8').read()
def rep(old,new):
    global s
    n=s.count(old)
    if n!=1: sys.exit(f'count {n}: {old[:90]!r}')
    s=s.replace(old,new)

# ===== 1. はやわざ「はこと さくらんぼ」 =====
rep("""      ${choice('mix','まぜまぜ','＋ と '+MINUS,masterCount(ADD)+masterCount(SUB),72)}
    </div>
  </section>`;
  app.querySelectorAll('.choice').forEach(b=>b.addEventListener('click',()=>go('sokko',b.dataset.mode)));""",
"""      ${choice('mix','まぜまぜ','＋ と '+MINUS,masterCount(ADD)+masterCount(SUB),72)}
    </div>
    <p class="menu-lead aid-lead">はこと さくらんぼを みながら</p>
    <div class="choice-row aid-row">
      <button class="choice" data-mode="add" data-aid="1">${sweet('a')}<span class="c-ex">8 + 5</span><span class="c-lb">たしざん</span><span class="c-m">はこ と さくらんぼ つき</span></button>
      <button class="choice" data-mode="sub" data-aid="1">${sweet('a')}<span class="c-ex">13 ${MINUS} 8</span><span class="c-lb">ひきざん</span><span class="c-m">はこ と さくらんぼ つき</span></button>
      <button class="choice" data-mode="mix" data-aid="1">${ICON_CHERRY}<span class="c-ex">＋ と ${MINUS}</span><span class="c-lb">まぜまぜ</span><span class="c-m">はこ と さくらんぼ つき</span></button>
    </div>
  </section>`;
  app.querySelectorAll('.choice').forEach(b=>b.addEventListener('click',()=>go('sokko',b.dataset.aid?{mode:b.dataset.mode,aid:true}:b.dataset.mode)));""")
rep("""function sokko(mode){
  startSession();
  const pool=mode==='add'?ADD:mode==='sub'?SUB:ADD.concat(SUB);
  const problems=pickFacts(pool,10).map(f=>({tokens:[f.a,f.op==='+'?'+':MINUS,f.b,'=','□'],ans:f.ans,fact:f}));
  flash({tag:tag('3','はやわざ',KIND[mode]),problems,hint:true,onEnd:r=>{""",
"""// aid：はこ（10のわく）と さくらんぼを みせた まま こたえる（★めいじんの きろくには いれない）
function aidScene(f){
  if(f.op==='+')return sceneHTML([{tokens:fill(f.a,'a')},{tokens:[]}],fill(f.b,'b'));
  return sceneHTML([{tokens:fill(10,'a')},{tokens:fill(f.a-10,'a')}],null);
}
function sokko(arg){
  startSession();
  const aid=!!(arg&&typeof arg==='object'&&arg.aid),mode=typeof arg==='object'&&arg?arg.mode:arg;
  const pool=mode==='add'?ADD:mode==='sub'?SUB:ADD.concat(SUB);
  const problems=pickFacts(pool,10).map(f=>{const p={tokens:[f.a,f.op==='+'?'+':MINUS,f.b,'=','□'],ans:f.ans,fact:f};
    if(aid){const sp=split(f);p.aid=true;p.visual=()=>aidScene(f);p.eqHTML=()=>cherryEq(f,{vals:{L:sp.L,R:sp.R},active:'main',buf:''});}
    return p;});
  flash({tag:tag('3','はやわざ',KIND[mode]+(aid?'・はこと さくらんぼ':'')),problems,hint:!aid,onEnd:r=>{""")
rep("go('result',{...r,from:'s3',mode,stamp:stp});","go('result',{...r,from:'s3',mode,aid,stamp:stp});")
rep('<div id="feq">${eqTokens(p.tokens)}</div>','<div id="feq">${p.eqHTML?p.eqHTML():eqTokens(p.tokens)}</div>')
rep("if(p.fact)record(p.fact,ok,ms,hinted);","if(p.fact)record(p.fact,ok,ms,hinted||!!p.aid);")
rep("{lb:'もう いちど',sub:KIND[r.mode],act:()=>go('sokko',r.mode)},",
    "{lb:'もう いちど',sub:KIND[r.mode]+(r.aid?'・はこと さくらんぼ':''),act:()=>go('sokko',r.aid?{mode:r.mode,aid:true}:r.mode)},")

# ===== 2. ストップウォッチ・タイマー =====
rep("""        <div class="stamp-grid">${st}</div>
      </div>
    </div>
""","""        <div class="stamp-grid">${st}</div>
      </div>
    </div>
    <div class="panel tm-panel" id="tmPanel">${tmHTML()}</div>
""")
rep("  const nb=$('#nameBtn');if(nb)nb.addEventListener('click',openNameSheet);\n",
    "  const nb=$('#nameBtn');if(nb)nb.addEventListener('click',openNameSheet);\n  tmBind();\n")
TM_JS=r"""
/* ---------- ストップウォッチ・タイマー（はじめの がめんだけに だす）---------- */
const TM_KEY='okashibako-timer';
const TM={mode:null,start:0,dur:0,sel:10,last:null};
try{const d=JSON.parse(localStorage.getItem(TM_KEY)||'null');if(d&&typeof d==='object')Object.assign(TM,{mode:d.mode||null,start:+d.start||0,dur:+d.dur||0,sel:+d.sel||10,last:d.last==null?null:+d.last});}catch(e){}
function tmSave(){try{localStorage.setItem(TM_KEY,JSON.stringify(TM));}catch(e){}}
function tmFmt(ms){const s=Math.max(0,Math.round(ms/1000));return `${Math.floor(s/60)}<small>ふん</small>${String(s%60).padStart(2,'0')}<small>びょう</small>`;}
function tmVal(){const now=Date.now();return TM.mode==='sw'?tmFmt(now-TM.start):TM.mode==='timer'?tmFmt(TM.start+TM.dur-now):'';}
function tmHTML(){
  if(TM.mode==='sw')return `<h2>ストップウォッチ <small>はかって いるよ</small></h2><div class="tm-run"><span class="tm-big" id="tmVal">${tmVal()}</span><button class="big-btn" id="tmStop">とめる</button></div>`;
  if(TM.mode==='timer')return `<h2>タイマー <small>${TM.dur/60000}ふん</small></h2><div class="tm-run"><span class="tm-big" id="tmVal">${tmVal()}</span><span class="tm-note">のこり</span><button class="big-btn ghost" id="tmCancel">やめる</button></div>`;
  return `<h2>じかんを はかる</h2><div class="tm-grid">
    <div class="tm-box"><b>ストップウォッチ</b><button class="big-btn" id="tmSw">スタート</button>${TM.last!=null?`<span class="tm-note">まえは ${tmFmt(TM.last)}</span>`:''}</div>
    <div class="tm-box"><b>タイマー</b><div class="seg" id="tmSeg">${[5,10,15,20,25,30].map(n=>`<button data-min="${n}" aria-pressed="${TM.sel===n}">${n}ふん</button>`).join('')}</div><button class="big-btn" id="tmTm">スタート</button></div>
  </div><p class="tm-note">あそんで いる あいだは みえないよ。タイマーは じかんに なると おしらせが でるよ。</p>`;
}
function tmRender(){const p=$('#tmPanel');if(p){p.innerHTML=tmHTML();tmBind();}}
function tmBind(){
  const b=id=>document.getElementById(id);
  if(b('tmSw'))b('tmSw').onclick=()=>{TM.mode='sw';TM.start=Date.now();tmSave();sfx('ok');tmRender();};
  if(b('tmStop'))b('tmStop').onclick=()=>{TM.last=Date.now()-TM.start;TM.mode=null;tmSave();sfx('done');tmRender();};
  if(b('tmCancel'))b('tmCancel').onclick=()=>{TM.mode=null;tmSave();tmRender();};
  if(b('tmTm'))b('tmTm').onclick=()=>{TM.mode='timer';TM.start=Date.now();TM.dur=TM.sel*60000;tmSave();sfx('ok');tmRender();};
  document.querySelectorAll('#tmSeg button').forEach(x=>x.onclick=()=>{TM.sel=+x.dataset.min;tmSave();document.querySelectorAll('#tmSeg button').forEach(y=>y.setAttribute('aria-pressed',String(y===x)));});
}
function tmFire(){
  const min=TM.dur/60000;TM.mode=null;tmSave();
  hush();sfx('boxdone');later(()=>sfx('unlock'),900);
  const m=$('#modal');m.hidden=false;
  m.innerHTML=`<div class="sheet tm-alert" role="alertdialog" aria-modal="true" aria-labelledby="tmT">
    <div class="tm-bell" aria-hidden="true">${miniCk(0)}</div>
    <h2 id="tmT">じかん だよ！</h2>
    <p>タイマーの ${min}ふんが たったよ。</p>
    <div class="sheet-foot" style="justify-content:center"><button class="big-btn" id="tmOk">わかった</button></div>
  </div>`;
  say(`時間だよ。${min}分 たったよ`);
  $('#tmOk').addEventListener('click',()=>{closeModal();tmRender();});
  $('#tmOk').focus();
}
setInterval(()=>{
  if(!TM.mode)return;
  if(TM.mode==='timer'&&Date.now()>=TM.start+TM.dur){tmFire();return;}
  const v=$('#tmVal');if(v)v.innerHTML=tmVal();
},500);
"""
rep("/* ---------- records ---------- */", TM_JS+"\n/* ---------- records ---------- */")
TM_CSS="""
/* ストップウォッチ・タイマー */
.tm-panel{margin-top:22px}
.tm-grid{display:grid;grid-template-columns:1fr 2fr;gap:18px}
.tm-box{display:flex;flex-direction:column;align-items:flex-start;gap:10px;background:#FFF8FA;border-radius:14px;padding:12px 14px}
.tm-box b{font-weight:900;font-size:17px}
.tm-run{display:flex;align-items:center;gap:16px;flex-wrap:wrap}
.tm-big{font-family:var(--f-num);font-weight:700;font-size:44px;line-height:1;font-variant-numeric:tabular-nums}
.tm-big small{font-family:var(--f-disp);font-size:.38em;font-weight:900;color:var(--muted);margin:0 .2em}
.tm-note{color:var(--muted);font-weight:700;font-size:14px;margin:8px 0 0}
.tm-alert{text-align:center;max-width:420px}
.tm-alert h2{font-size:30px;color:var(--accent)}
.tm-alert p{font-size:20px;font-weight:900}
.tm-bell{width:96px;height:96px;margin:0 auto 6px;animation:tmring .5s ease-in-out 6}
.tm-bell svg{width:100%;height:100%}
@keyframes tmring{25%{transform:rotate(-12deg)}75%{transform:rotate(12deg)}}
@media (max-width:820px){.tm-grid{grid-template-columns:1fr}}
.aid-lead{margin-top:26px}
"""
rep("</style>\n</head>", TM_CSS+"</style>\n</head>")

# ===== 3. はりを クリックで えらんで、やじるしキーで うごかす =====
rep("""    cl.toggle('drag-long',!!(d&&d.long));cl.toggle('drag-short',!!(d&&d.short));return C;};""",
"""    cl.toggle('drag-long',!!(d&&d.long));cl.toggle('drag-short',!!(d&&d.short));
    if(!d)C.sel=null;else if(!C.sel||!d[C.sel])C.sel=d.long?'long':'short';
    cl.toggle('sel-long',C.sel==='long');cl.toggle('sel-short',C.sel==='short');if(C.onSel)C.onSel(C.sel);return C;};
  C.select=h=>{const d=C.o.drag;if(!d||!d[h])return C;if(C.sel!==h)sfx('tap',h==='long'?4:1);C.sel=h;host.classList.toggle('sel-long',h==='long');host.classList.toggle('sel-short',h==='short');if(C.onSel)C.onSel(h);return C;};
  C.step=dir=>{if(C.sel)C.nudge(C.sel,dir);return C;};""")
rep("""    const h=d.long&&d.short?(p.r>60?'long':'short'):d.long?'long':d.short?'short':null;
    if(!h)return;
    e.preventDefault();try{svg.setPointerCapture(e.pointerId);}catch(_){}
    const cur=Math.round(C.t);C.t=cur;
    dg={hand:h,last:p.a/6,raw:cur+nrm(p.a/6-mod(cur,60),60)};
    host.classList.add('dragging');moveTo(p);});
  svg.addEventListener('pointermove',e=>{if(dg){e.preventDefault();moveTo(P(e));}});""",
"""    const h=d.long&&d.short?(p.r>60?'long':'short'):d.long?'long':d.short?'short':null;
    if(!h)return;
    // クリック＝はりを えらぶ だけ。すこし うごかしたら ドラッグ
    C.select(h);
    e.preventDefault();try{svg.setPointerCapture(e.pointerId);}catch(_){}
    C.t=Math.round(C.t);
    dg={hand:h,x:e.clientX,y:e.clientY,moved:false};});
  svg.addEventListener('pointermove',e=>{if(!dg)return;e.preventDefault();
    if(!dg.moved){if(Math.hypot(e.clientX-dg.x,e.clientY-dg.y)<8)return;dg.moved=true;host.classList.add('dragging');
      const p=P(e),cur=Math.round(C.t);dg.last=p.a/6;dg.raw=cur+nrm(p.a/6-mod(cur,60),60);}
    moveTo(P(e));});""")
rep("""    $('#side').innerHTML=`<button class="big-btn ck-done" id="doneBtn">できた！</button>${hintBtn()}<p class="kb-hint">${d.short&&d.long?'はりの さきの まるを つかんで まわしてね<br>やじるしキー ← → で ながい はり、↑ ↓ で みじかい はり':'はりの さきの まるを つかんで まわしてね<br>やじるしキーでも うごかせるよ'}</p>`;
    bindHint();""",
"""    const both=d.short&&d.long;
    $('#side').innerHTML=`${both?`<div class="ck-pick"><button class="ckp ckp-l" data-h="long">ながい はり</button><button class="ckp ckp-s" data-h="short">みじかい はり</button></div>`:''}
      <div class="ck-move"><button class="ckm" data-v="-1" aria-label="もどす">◀</button><button class="ckm" data-v="1" aria-label="すすめる">▶</button></div>
      <button class="big-btn ck-done" id="doneBtn">できた！</button>${hintBtn()}
      <p class="kb-hint">${both?'うごかす はりを クリックして えらんでね。<br>':''}やじるしキー（← →）で うごくよ</p>`;
    bindHint();
    const selUI=h=>$('#side').querySelectorAll('.ckp').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.h===h)));
    C.onSel=selUI;selUI(C.sel);
    $('#side').querySelectorAll('.ckp').forEach(b=>b.addEventListener('click',()=>C.select(b.dataset.h)));
    $('#side').querySelectorAll('.ckm').forEach(b=>b.addEventListener('click',()=>C.step(+b.dataset.v)));""")
rep("""    K={enter:submit,hint:()=>doHint(),arrow:dir=>{const v=(dir==='Right'||dir==='Up')?1:-1;
      if(dir==='Left'||dir==='Right')C.nudge(d.long?'long':'short',v);else C.nudge(d.short?'short':'long',v);}};""",
"""    K={enter:submit,hint:()=>doHint(),arrow:dir=>C.step((dir==='Right'||dir==='Up')?1:-1)};""")
SEL_CSS="""
/* はりを えらぶ */
.ck.sel-long .h-long .knob{fill:#3E8FD6;stroke:#fff}
.ck.sel-short .h-short .knob{fill:#EE5F86;stroke:#fff}
.ck.sel-long .hl{filter:drop-shadow(0 0 6px rgba(62,143,214,.95))}
.ck.sel-short .hs{filter:drop-shadow(0 0 6px rgba(238,95,134,.95))}
.ck-pick{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.ckp{border:3px solid var(--edge);background:var(--paper);border-radius:14px;padding:10px 6px;font-weight:900;font-size:17px}
.ckp-l{color:#2F7FC6}.ckp-s{color:#E04F7A}
.ckp-l[aria-pressed="true"]{background:#3E8FD6;border-color:#3E8FD6;color:#fff}
.ckp-s[aria-pressed="true"]{background:#EE5F86;border-color:#EE5F86;color:#fff}
.ck-move{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.ckm{height:58px;border:0;border-radius:14px;background:var(--paper);box-shadow:0 4px 0 var(--edge);font-size:26px;color:var(--muted)}
.ckm:active{transform:translateY(3px);box-shadow:0 1px 0 var(--edge)}
"""
rep("</style>\n</head>", SEL_CSS+"</style>\n</head>")
# おうちの方へ
rep("針を動かして時刻に合わせる問題（マウスでドラッグ／矢印キー）","針を動かして時刻に合わせる問題（動かす針をクリックで選び、矢印キーか ◀ ▶ ボタンで動かす。ドラッグも可）")
open('app2.html','w',encoding='utf-8').write(s)
print('ok')
