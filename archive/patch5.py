import sys
s=open('live5.html',encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old)
    if n!=cnt: sys.exit(f'count {n}: {old[:90]!r}')
    s=s.replace(old,new)
# ばんごう を ずらす
rep("""      ${step('s1','1','10を つくろう','あと いくつで 10？','つぎは さくらんぼ ▶')}
      ${step('s2','2','さくらんぼ','10を つくって とく','つぎは はやわざ ▶')}
      ${step('s3','3','はやわざ','すぐに こたえる','つぎは けいそく ▶')}
      ${step('s4','4','けいそく','じかんを はかる','ベストを めざそう')}""",
"""      ${step('s1','1','10を つくろう','あと いくつで 10？','つぎは いくつと いくつ ▶')}
      ${step('ik','2','いくつと いくつ','2と □で 8','つぎは さくらんぼ ▶')}
      ${step('s2','3','さくらんぼ','10を つくって とく','つぎは はやわざ ▶')}
      ${step('s3','4','はやわざ','すぐに こたえる','つぎは けいそく ▶')}
      ${step('s4','5','けいそく','じかんを はかる','ベストを めざそう')}""")
rep("""<div class="steps">
      ${step('s1'""","""<div class="steps s5">
      ${step('s1'""")
rep("${tag('2','さくらんぼ','10を つくって とこう')}","${tag('3','さくらんぼ','10を つくって とこう')}")
rep("${tag('2','さくらんぼ',(op==='+'","${tag('3','さくらんぼ',(op==='+'")
rep("${tag('3','はやわざ','すぐに こたえよう')}","${tag('4','はやわざ','すぐに こたえよう')}")
rep("flash({tag:tag('3','はやわざ',KIND[mode]","flash({tag:tag('4','はやわざ',KIND[mode]")
rep("${tag('4','けいそく','かかった じかんを はかろう')}","${tag('5','けいそく','かかった じかんを はかろう')}")
rep("${tag('4','けいそく',KIND[cfg.mode]","${tag('5','けいそく',KIND[cfg.mode]")
rep('<span class="sticker">2</span><b>5もん クリア！</b>','<span class="sticker">3</span><b>5もん クリア！</b>')
rep('<span class="sticker">4</span><b>けいそく けっか</b>','<span class="sticker">5</span><b>けいそく けっか</b>')
rep("r.from==='e'?EMODES[r.cfg.m].no:r.from==='s1'?'1':'3'}","r.from==='e'?EMODES[r.cfg.m].no:r.from==='s1'?'1':r.from==='ik'?'2':r.from==='t3'?'3':'4'}")
rep("""      <li><b>2 さくらんぼ</b>：おかしの箱（1箱＝10こ＝10のわく）で考える → さくらんぼだけで解く</li>
      <li><b>3 はやわざ</b>：答えだけを入力。まだの問題・苦手な問題ほど多く出ます</li>
      <li><b>4 けいそく</b>：""","""      <li><b>2 いくつといくつ</b>：「2と□で8」「8は2と□」（合計9まで）。かくれたおかしの数を考えます</li>
      <li><b>3 さくらんぼ</b>：おかしの箱（1箱＝10こ＝10のわく）で考える → さくらんぼだけで解く</li>
      <li><b>4 はやわざ</b>：答えだけを入力。まだの問題・苦手な問題ほど多く出ます</li>
      <li><b>5 けいそく</b>：""")
# けっか がめん
rep("  const opts=r.from==='t3'?[","""  const opts=r.from==='ik'?[
    {lb:'もう いちど',sub:'いくつと いくつ・'+IK_KIND[r.kind],act:()=>go('ikplay',r.kind)},
    {lb:'べつの かたちに する',sub:'いくつと いくつ',act:()=>go('ik')},
    {lb:'さくらんぼを やる',act:()=>go('s2')},
    END
  ]:r.from==='t3'?[""")
rep("    {lb:'もう いちど',sub:'10を つくろう',act:()=>go('s1')},\n    {lb:'さくらんぼを やる',act:()=>go('s2')},",
    "    {lb:'もう いちど',sub:'10を つくろう',act:()=>go('s1')},\n    {lb:'いくつと いくつを やる',act:()=>go('ik')},")
JS=r"""
/* ---------- 2 いくつと いくつ（ごうけい 9まで）---------- */
// 「a と □ で n」「n は a と □」。n は 2〜9、a は 1〜n−1
const IK=[];for(let n=2;n<=9;n++)for(let a=1;a<n;a++)IK.push({a,n,ans:n-a});
const IK_KIND={to:'2と □で 8',wa:'8は 2と □',mix:'まぜまぜ'};
function ikVis(f,done){
  const known=fill(f.a,'a').map(()=>`<span class="ik-c">${sweet('a')}</span>`).join('');
  const hid=Array(f.ans).fill(0).map((_,i)=>done?`<span class="ik-c">${sweet('b',' board')}</span>`:'<span class="ik-c ik-hide">？</span>').join('');
  return `<div class="ik-vis"><div class="ik-plate"><span class="ik-lb">ぜんぶで ${f.n}こ</span><div class="ik-row">${known}${hid}</div></div></div>`;
}
function ikEq(f,form){
  const sl='<span class="term"><span class="slot active" data-slot="main"></span></span>',w=t=>`<span class="opr ik-w">${t}</span>`,nn=x=>`<span class="n">${x}</span>`;
  return `<div class="eq ik-eq">${form==='to'?nn(f.a)+w('と')+sl+w('で')+nn(f.n):nn(f.n)+w('は')+nn(f.a)+w('と')+sl}</div>`;
}
function ik(){
  app.innerHTML=`<section class="menu">
    ${tag('2','いくつと いくつ','9までの かず')}
    <p class="menu-lead">かくれた おかしは なんこ かな？</p>
    <div class="choice-row">
      <button class="choice" data-k="to">${sweet('a')}<span class="c-ex">2と □で 8</span><span class="c-lb">あわせて いくつ</span></button>
      <button class="choice" data-k="wa">${sweet('a')}<span class="c-ex">8は 2と □</span><span class="c-lb">わけると いくつ</span></button>
      <button class="choice" data-k="mix">${sweet('a')}<span class="c-ex">まぜまぜ</span><span class="c-lb">どちらも でるよ</span></button>
    </div>
  </section>`;
  app.querySelectorAll('.choice').forEach(b=>b.addEventListener('click',()=>go('ikplay',b.dataset.k)));
}
function ikplay(kind){
  startSession();
  const list=shuffle(IK).slice(0,10);
  const problems=list.map((f,i)=>{const form=kind==='mix'?(i%2?'wa':'to'):kind;
    return {ans:f.ans,tokens:[],prompt:form==='to'?`${f.a}こと なんこで ${f.n}こ？`:`${f.n}こは ${f.a}こと なんこ？`,
      visual:()=>ikVis(f,false),eqHTML:()=>ikEq(f,form),
      explain:()=>ikVis(f,true)+`<div class="helpers"><div class="helper">${form==='to'?`${f.a} と ${f.ans} で ${f.n}`:`${f.n} は ${f.a} と ${f.ans}`}</div></div>`};});
  flash({tag:tag('2','いくつと いくつ',IK_KIND[kind]),problems,hint:false,onEnd:r=>go('result',{...r,from:'ik',kind})});
}
"""
rep("/* ---------- records ---------- */", JS+"\n/* ---------- records ---------- */")
rep("const SCREENS={home,","const SCREENS={ik,ikplay,home,")
CSS="""
/* いくつと いくつ */
.steps.s5{grid-template-columns:repeat(5,1fr);gap:14px}
.steps.s5 .mc-name{font-size:clamp(17px,1.9vw,23px)}
.steps.s5 .mc-band{font-size:12px;padding:7px 10px}
.ik-vis{display:flex;justify-content:center}
.ik-plate{position:relative;background:var(--paper);border:4px solid #F6D2DA;border-radius:28px;padding:22px 22px 14px}
.ik-lb{position:absolute;top:-14px;left:50%;transform:translateX(-50%);background:#F6D2DA;color:var(--ink);font-weight:900;font-size:14px;border-radius:999px;padding:2px 14px;white-space:nowrap}
.ik-row{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;max-width:470px;--seat:clamp(34px,4vw,46px)}
.ik-c{display:grid;place-items:center;width:var(--seat);height:var(--seat)}
.ik-hide{border-radius:50%;background:repeating-linear-gradient(45deg,#EAF3FC 0 6px,#DCEBFA 6px 12px);border:3px dashed #93C4F2;color:#3E8FD6;font-weight:900;font-size:20px}
.ik-eq .ik-w{font-family:var(--f-disp);font-weight:900;font-size:.62em;color:var(--muted);margin:0 .08em}
@media (max-width:820px){.steps.s5{grid-template-columns:1fr}}
"""
rep("</style>\n</head>", CSS+"</style>\n</head>")
open('app5.html','w',encoding='utf-8').write(s);print('ok')
