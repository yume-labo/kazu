import sys
s=open('app3.html',encoding='utf-8').read()
def rep(old,new):
    global s
    n=s.count(old)
    if n!=1: sys.exit(f'count {n}: {old[:90]!r}')
    s=s.replace(old,new)
JS=r"""
/* ---------- 3つの かず（くりあがり なし／あり）---------- */
// くりあがり：いちの くらいが 10を こえる たしざん（ちょうど 10に なる 8+2 は ふくめない）
// くりさがり：10より 大きい かずから、いちの くらいより 大きい かずを ひく（10−3 は ふくめない）
function t3IsC(x,o,y){return o==='+'?(x%10+y>=10&&x+y!==10):(x>10&&x%10<y);}
function t3Pool(carry,op){
  const ops=op==='add'?[['+','+']]:op==='sub'?[['-','-']]:[['+','-'],['-','+']];
  const out=[];
  for(let a=1;a<=18;a++)for(let b=1;b<=9;b++)for(let c=1;c<=9;c++)for(const o of ops){
    const r1=o[0]==='+'?a+b:a-b;if(r1<1||r1>20)continue;
    const r2=o[1]==='+'?r1+c:r1-c;if(r2<1||r2>20)continue;
    const c1=t3IsC(a,o[0],b),c2=t3IsC(r1,o[1],c);
    if((c1||c2)!==carry)continue;
    out.push({a,b,c,o0:o[0],o1:o[1],r1,r2,c1,c2});
  }
  return out;
}
function t3Pick(carry,op,n){
  const pool=t3Pool(carry,op),sm=shuffle(pool.filter(q=>q.a<=10)),bg=shuffle(pool.filter(q=>q.a>10));
  const ns=Math.min(sm.length,Math.ceil(n*.6));return shuffle(sm.slice(0,ns).concat(bg.slice(0,n-ns)));
}
const t3O=o=>o==='+'?'+':MINUS;
function t3Fact(x,o,y){const key=x+(o==='+'?'+':'-')+y;return (o==='+'?ADD:SUB).find(f=>f.key===key)||null;}
function t3Str(q){return `${q.a} ${t3O(q.o0)} ${q.b} ${t3O(q.o1)} ${q.c}`;}
function t3Help(q){return `<div class="helpers"><div class="helper">${q.a} ${t3O(q.o0)} ${q.b} = ${q.r1}</div><div class="helper">${q.r1} ${t3O(q.o1)} ${q.c} = ${q.r2}</div></div>`;}
const T3EX={0:{add:'3 + 2 + 4',sub:`9 ${MINUS} 3 ${MINUS} 2`,mix:`8 ${MINUS} 3 + 2`},1:{add:'9 + 4 + 3',sub:`13 ${MINUS} 5 ${MINUS} 2`,mix:`8 + 5 ${MINUS} 6`}};
const T3MODE={step:'じゅんばんに',once:'いっきに'};
function t3HomeHTML(){
  return `<h2 class="play-h">3つの かずで あそぶ</h2>
  <div class="t3home">
    <button class="menu-card" data-t3="0"><span class="mc-name">くりあがり なし</span><span class="mc-sub">${T3EX[0].add}、${T3EX[0].mix}</span><span class="mc-band">はじめは こちら ▶</span></button>
    <button class="menu-card t3c" data-t3="1"><span class="mc-name">くりあがり あり</span><span class="mc-sub">${T3EX[1].add}、${T3EX[1].sub}</span><span class="mc-band">さくらんぼも つかえるよ ▶</span></button>
  </div>`;
}
function t3menu(carry){
  carry=+carry;
  const cell=(mode,op)=>`<button class="choice" data-mode="${mode}" data-op="${op}"><span class="c-ex">${T3EX[carry][op]}</span><span class="c-m">${mode==='step'?'2つずつ じゅんばんに':'こたえを いっきに'}</span></button>`;
  app.innerHTML=`<section class="menu">
    ${tag('3',carry?'くりあがり あり':'くりあがり なし','3つの かず')}
    <p class="menu-lead">まえから じゅんばんに けいさん するよ。</p>
    <div class="t3grid">
      <span></span><span class="col-h">たしざん</span><span class="col-h">ひきざん</span><span class="col-h">まぜまぜ</span>
      <span class="row-h">① じゅんばんに<br>（2つずつ）</span>${cell('step','add')}${cell('step','sub')}${cell('step','mix')}
      <span class="row-h">② いっきに</span>${cell('once','add')}${cell('once','sub')}${cell('once','mix')}
    </div>
  </section>`;
  app.querySelectorAll('.choice').forEach(b=>b.addEventListener('click',()=>go('t3play',{carry,op:b.dataset.op,mode:b.dataset.mode})));
}
function t3play(cfg){
  startSession();
  const step=cfg.mode==='step',list=t3Pick(!!cfg.carry,cfg.op,step?5:10),problems=[];
  list.forEach(q=>{
    const full=t3Str(q);
    if(step){
      const f1=q.c1?t3Fact(q.a,q.o0,q.b):null,f2=q.c2?t3Fact(q.r1,q.o1,q.c):null;
      problems.push({tokens:[q.a,t3O(q.o0),q.b,'=','□'],ans:q.r1,fact:f1||undefined,
        prompt:`<span class="t3-full"><u>${q.a} ${t3O(q.o0)} ${q.b}</u> ${t3O(q.o1)} ${q.c}</span><br>まず まえの 2つ`,
        explain:()=>`<div class="t3-full">${full}</div>`+t3Help(q)});
      problems.push({tokens:[q.r1,t3O(q.o1),q.c,'=','□'],ans:q.r2,fact:f2||undefined,
        prompt:`<span class="t3-full">${full} → <u>${q.r1} ${t3O(q.o1)} ${q.c}</u></span><br>つぎに のこりを けいさん`,
        explain:()=>`<div class="t3-full">${full}</div>`+t3Help(q)});
    }else{
      problems.push({tokens:[q.a,t3O(q.o0),q.b,t3O(q.o1),q.c,'=','□'],ans:q.r2,
        explain:()=>t3Help(q)});
    }
  });
  flash({tag:tag('3',cfg.carry?'くりあがり あり':'くりあがり なし','3つの かず・'+T3MODE[cfg.mode]+'・'+KIND[cfg.op]),problems,hint:!!cfg.carry&&step,
    onEnd:r=>go('result',{...r,from:'t3',cfg})});
}
"""
rep("/* ---------- records ---------- */", JS+"\n/* ---------- records ---------- */")
rep("    ${eHomeHTML()}\n","    ${eHomeHTML()}\n    ${t3HomeHTML()}\n")
rep("  app.querySelectorAll('[data-ego]')","  app.querySelectorAll('[data-t3]').forEach(b=>b.addEventListener('click',()=>go('t3menu',b.dataset.t3)));\n  app.querySelectorAll('[data-ego]')")
rep("  const opts=r.from==='e'?[","""  const opts=r.from==='t3'?[
    {lb:'もう いちど',sub:T3MODE[r.cfg.mode]+'・'+KIND[r.cfg.op],act:()=>go('t3play',r.cfg)},
    r.cfg.mode==='step'?{lb:'いっきに とく',sub:KIND[r.cfg.op],act:()=>go('t3play',{...r.cfg,mode:'once'})}:{lb:'じゅんばんに とく',sub:KIND[r.cfg.op],act:()=>go('t3play',{...r.cfg,mode:'step'})},
    {lb:'べつの けいさんに する',sub:r.cfg.carry?'くりあがり あり':'くりあがり なし',act:()=>go('t3menu',r.cfg.carry)},
    END
  ]:r.from==='e'?[""")
rep("const SCREENS={home,zukan,s1,s2,s3,s4,guided,gresult,sokko,keisoku,kresult,result,rec,ckplay,cresult,emenu,eplay};",
    "const SCREENS={home,zukan,s1,s2,s3,s4,guided,gresult,sokko,keisoku,kresult,result,rec,ckplay,cresult,emenu,eplay,t3menu,t3play};")
rep("    <h3>とけい（7ステップ）</h3>","    <h3>3つのかず</h3>\n    <p>「くりあがりなし」と「くりあがり・くりさがりあり」に分かれています（どちらも答えは20まで）。①じゅんばんに：前の2つ→残り、の2回に分けて答えます（5問）。くりあがりのある段では「さくらんぼをみる」も使えます。②いっきに：答えだけを入れます（10問）。</p>\n    <h3>とけい（7ステップ）</h3>")
CSS="""
/* 3つの かず */
.t3home{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:14px}
.t3home .menu-card{padding-top:20px}
.t3home .t3c .mc-band{background:var(--accent)}
.t3grid{display:grid;grid-template-columns:auto repeat(3,1fr);gap:14px 18px;margin-top:18px;align-items:stretch}
.t3grid .c-ex{font-size:30px}
.t3-full{font-family:var(--f-num);font-weight:600;font-size:1.25em;letter-spacing:.02em}
.t3-full u{text-decoration:none;background:linear-gradient(transparent 62%,#FBE3A6 62%);padding:0 .1em}
div.t3-full{font-size:30px;margin-bottom:4px}
@media (max-width:820px){.t3home,.t3grid{grid-template-columns:1fr}}
"""
rep("</style>\n</head>", CSS+"</style>\n</head>")
open('app4.html','w',encoding='utf-8').write(s);print('ok')
