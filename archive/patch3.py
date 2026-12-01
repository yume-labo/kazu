import sys
s=open('live3.html',encoding='utf-8').read()
def rep(old,new):
    global s
    n=s.count(old)
    if n!=1: sys.exit(f'count {n}: {old[:90]!r}')
    s=s.replace(old,new)

EJS=r"""
/* ---------- やさしい けいさん（くりあがり・くりさがり なし）---------- */
// 10まで：1けた どうし（こたえ 10まで）／ 20まで：10と いくつ ＋ 1けた（いちの くらいで くりあがらない）
const E10A=[],E10S=[],E20A=[],E20S=[];
for(let a=1;a<=9;a++)for(let b=1;b<=9;b++)if(a+b<=10)E10A.push({op:'+',a,b,ans:a+b});
for(let a=2;a<=10;a++)for(let b=1;b<a;b++)E10S.push({op:'-',a,b,ans:a-b});
for(let a=10;a<=18;a++)for(let b=1;b<=9;b++)if(a%10+b<=9)E20A.push({op:'+',a,b,ans:a+b});
for(let a=11;a<=19;a++)for(let b=1;b<=a%10;b++)E20S.push({op:'-',a,b,ans:a-b});
const EMODES={
  pic:{no:'1',name:'えで かんがえる',sub:'おかしを みて とく',pic:true,fast:false},
  num:{no:'2',name:'しきだけ',sub:'すうじだけで とく',pic:false,fast:false},
  fpic:{no:'3',name:'はやわざ えつき',sub:'おかしを みながら すぐ',pic:true,fast:true},
  fnum:{no:'4',name:'はやわざ',sub:'すぐに こたえる',pic:false,fast:true}
};
const ERANGE={'10':'10まで','20':'20まで','all':'ぜんぶ'};
function ePool(op,range){
  const r=range||'10',A=r==='10'?E10A:r==='20'?E20A:E10A.concat(E20A),Sb=r==='10'?E10S:r==='20'?E20S:E10S.concat(E20S);
  return op==='add'?A:op==='sub'?Sb:A.concat(Sb);
}
// え：10この はこ（10のわく）と おさら
function eScene(f,done){
  const big=f.a>10||(f.op==='+'&&f.a===10);
  if(f.op==='+'){
    const one=big?f.a-10:f.a;
    const tk=done?[...fill(one,'a'),...fill(f.b,'b')]:fill(one,'a');
    const boxes=big?[{tokens:fill(10,'a')},{tokens:tk}]:[{tokens:tk,label:''}];
    return sceneHTML(boxes,done?null:fill(f.b,'b'));
  }
  const one=big?f.a-10:f.a;
  const tk=done?[...fill(one-f.b,'a'),...fill(f.b,'x')]:fill(one,'a');
  return sceneHTML(big?[{tokens:fill(10,'a')},{tokens:tk}]:[{tokens:tk,label:''}],null);
}
function eHomeHTML(){
  const st=(m,band)=>{const M=EMODES[m];return `<div class="step"><span class="sticker" aria-hidden="true">${M.no}</span><button class="menu-card" data-ego="${m}"><span class="mc-name">${M.name}</span><span class="mc-sub">${M.sub}</span><span class="mc-band">${band}</span></button></div>`;};
  return `<h2 class="play-h">やさしい けいさんで あそぶ <small class="play-sm">くりあがり・くりさがり なし</small></h2>
    <div class="steps esteps">${st('pic','つぎは しきだけ ▶')}${st('num','つぎは はやわざ えつき ▶')}${st('fpic','つぎは はやわざ ▶')}${st('fnum','★を あつめよう')}</div>`;
}
function emenu(m){
  const M=EMODES[m],rg=S.settings.erange||'10';
  const ex=op=>rg==='20'?(op==='add'?'13 + 4':`17 ${MINUS} 5`):(op==='add'?'3 + 4':`8 ${MINUS} 5`);
  const ic=M.pic?sweet('a'):'';
  app.innerHTML=`<section class="menu emenu">
    ${tag(M.no,M.name,'やさしい けいさん')}
    <p class="menu-lead">${M.fast?'ぱっと こたえられたら ★ が もらえるよ。':M.pic?'おかしを かぞえて こたえよう。':'しきを みて こたえよう。'}</p>
    <div class="e-range"><span>かずは</span><div class="seg" id="eSeg">${Object.keys(ERANGE).map(k=>`<button data-r="${k}" aria-pressed="${rg===k}">${ERANGE[k]}</button>`).join('')}</div></div>
    <div class="choice-row">
      <button class="choice" data-op="add">${ic}<span class="c-ex">${ex('add')}</span><span class="c-lb">たしざん</span></button>
      <button class="choice" data-op="sub">${ic}<span class="c-ex">${ex('sub')}</span><span class="c-lb">ひきざん</span></button>
      <button class="choice" data-op="mix">${ic}<span class="c-ex">＋ と ${MINUS}</span><span class="c-lb">まぜまぜ</span></button>
    </div>
  </section>`;
  app.querySelectorAll('#eSeg button').forEach(b=>b.addEventListener('click',()=>{S.settings.erange=b.dataset.r;save();sfx('tap',2);go('emenu',m);}));
  app.querySelectorAll('.choice').forEach(b=>b.addEventListener('click',()=>go('eplay',{m,op:b.dataset.op,range:S.settings.erange||'10'})));
}
function eplay(cfg){
  startSession();
  const M=EMODES[cfg.m];
  const list=shuffle(ePool(cfg.op,cfg.range)).slice(0,10);
  const problems=list.map(f=>{const p={tokens:[f.a,f.op==='+'?'+':MINUS,f.b,'=','□'],ans:f.ans,
      explain:()=>eScene(f,true)+`<div class="helpers"><div class="helper">${f.a} ${f.op==='+'?'+':MINUS} ${f.b} = ${f.ans}</div></div>`};
    if(M.pic){p.prompt=f.op==='+'?'おかしは ぜんぶで なんこ？':`${f.b}こ たべると、のこりは なんこ？`;p.visual=()=>eScene(f,false);}
    return p;});
  flash({tag:tag(M.no,M.name,KIND[cfg.op]+'・'+ERANGE[cfg.range]),problems,hint:false,onEnd:r=>{
    let stp=null;
    if(M.fast){stp={d:md(),fast:r.fast,op:cfg.op};S.stamps.push(stp);if(S.stamps.length>300)S.stamps=S.stamps.slice(-300);save();}
    go('result',{...r,from:'e',cfg,stamp:stp});
  }});
}
"""
rep("/* ---------- records ---------- */", EJS+"\n/* ---------- records ---------- */")
rep("    ${ckHomeHTML()}\n","    ${eHomeHTML()}\n    ${ckHomeHTML()}\n")
rep("  tmBind();\n","  tmBind();\n  app.querySelectorAll('[data-ego]').forEach(b=>b.addEventListener('click',()=>go('emenu',b.dataset.ego)));\n")
rep("""  const opts=r.from==='s1'?[""","""  const opts=r.from==='e'?[
    {lb:'もう いちど',sub:EMODES[r.cfg.m].name+'・'+KIND[r.cfg.op],act:()=>go('eplay',r.cfg)},
    {lb:'べつの けいさんに する',sub:EMODES[r.cfg.m].name,act:()=>go('emenu',r.cfg.m)},
    r.cfg.m==='pic'?{lb:'しきだけで やる',sub:KIND[r.cfg.op],act:()=>go('eplay',{...r.cfg,m:'num'})}
    :r.cfg.m==='num'?{lb:'はやわざに する',sub:KIND[r.cfg.op],act:()=>go('eplay',{...r.cfg,m:'fnum'})}
    :{lb:'えで かんがえる',sub:KIND[r.cfg.op],act:()=>go('eplay',{...r.cfg,m:'pic'})},
    END
  ]:r.from==='s1'?[""")
rep("""<span class="sticker">${r.from==='s1'?'1':'3'}</span>""","""<span class="sticker${r.from==='e'?' e-st':''}">${r.from==='e'?EMODES[r.cfg.m].no:r.from==='s1'?'1':'3'}</span>""")
rep("""<p class="res-num">${r.from==='s3'?""","""<p class="res-num">${r.from==='s3'||(r.from==='e'&&EMODES[r.cfg.m].fast)?""")
rep("const SCREENS={home,zukan,s1,s2,s3,s4,guided,gresult,sokko,keisoku,kresult,result,rec,ckplay,cresult};",
    "const SCREENS={home,zukan,s1,s2,s3,s4,guided,gresult,sokko,keisoku,kresult,result,rec,ckplay,cresult,emenu,eplay};")
rep("  return `<h3>とけい（7ステップ）</h3>","  return `<h3>やさしいけいさん（くりあがり・くりさがりなし）</h3>\n    <p>10まで（3+4、8−5など）と20まで（13+4、17−5など）を選べます。1 えでかんがえる（おかしの絵を見て解く）→ 2 しきだけ → 3 はやわざ えつき → 4 はやわざ の順です。はやわざはタイムで★が付き、はんこがもらえます。各10問です。</p>\n    <h3>とけい（7ステップ）</h3>")
ECSS="""
/* やさしい けいさん */
.play-sm{font-size:15px;color:var(--muted);font-weight:700;letter-spacing:0;margin-left:8px}
.esteps .sticker,.emenu .tag .sticker,.e-st{background:var(--mint)}
.esteps::before{background:radial-gradient(circle,var(--mint) 3.5px,transparent 4.5px) 0 50%/22px 10px repeat-x}
.e-range{display:flex;align-items:center;gap:12px;margin:0 0 16px;font-weight:900}
.e-range .seg button{font-size:16px;padding:8px 18px}
"""
rep("</style>\n</head>", ECSS+"</style>\n</head>")
open('app3.html','w',encoding='utf-8').write(s)
print('ok')
