
/* =====================================================================
   とけい — なんじ／なんじはん／5とびの ふん／なんじ なんぷん／
            ごぜん・しょうご・ごご／あと なんぷん／なんじかん
   ・みじかい はり＝ピンク（じ）、ながい はり＝あお（ふん）
   ・せいかい すると おかしが 1こ（けいさんと おなじ はこ）
   ===================================================================== */
const CK_H='#EE5F86',CK_M='#3E8FD6';
const CKDBG={};
const mod=(x,p)=>((x%p)+p)%p;
const nrm=(x,p)=>{x=mod(x,p);return x>p/2?x-p:x;};
const rnd=(a,b)=>a+Math.floor(Math.random()*(b-a+1));
const fun=m=>[1,3,4,6,8,0].includes(m%10)?'ぷん':'ふん';
function hm(t){t=mod(Math.round(t),720);let h=Math.floor(t/60);const m=t%60;if(h===0)h=12;return {h,m};}
function tTxt(t,half){const {h,m}=hm(t);if(m===0)return `${h}じ`;if(half&&m===30)return `${h}じはん`;return `${h}じ ${m}${fun(m)}`;}
function tVo(t,half){const {h,m}=hm(t);if(m===0)return `${h}時`;if(half&&m===30)return `${h}時半`;return `${h}時${m}分`;}
function dTxt(min){const h=Math.floor(min/60),m=min%60;return (h?`${h}じかん`:'')+(m?`${h?' ':''}${m}${fun(m)}`:'');}
function dVo(min){const h=Math.floor(min/60),m=min%60;return (h?`${h}時間`:'')+(m?`${m}分`:'');}
function apTxt(h24){if(h24===12)return 'しょうご';return (h24<12?'ごぜん ':'ごご ')+(h24%12||12)+'じ';}
function apVo(h24){if(h24===12)return '正午';return (h24<12?'午前':'午後')+(h24%12||12)+'時';}
function apT(m24){if(m24===720)return 'しょうご';return (m24<720?'ごぜん ':'ごご ')+tTxt(m24,true);}
function apV(m24){if(m24===720)return '正午';return (m24<720?'午前':'午後')+tVo(m24,true);}
const CK_LEGEND='<div class="ck-legend"><span><i class="lg-h"></i>みじかい はり → <b class="uh">じ</b></span><span><i class="lg-m"></i>ながい はり → <b class="um">ふん</b></span></div>';
const CKW=ms=>new Promise(r=>later(r,ms));

/* ---------- とけいの え ---------- */
function ckArc(a1,a2,R){const P=a=>{const r=a*Math.PI/180;return (R*Math.sin(r)).toFixed(2)+' '+(-R*Math.cos(r)).toFixed(2);};return `M${P(a1)}A${R} ${R} 0 ${a2-a1>180?1:0} 1 ${P(a2)}`;}
function ckWedge(a1,a2,R){if(a2-a1>=359.9)return CIRC(0,0,R);const r=a=>a*Math.PI/180;return `M0 0L${(R*Math.sin(r(a1))).toFixed(2)} ${(-R*Math.cos(r(a1))).toFixed(2)}A${R} ${R} 0 ${a2-a1>180?1:0} 1 ${(R*Math.sin(r(a2))).toFixed(2)} ${(-R*Math.cos(r(a2))).toFixed(2)}Z`;}
function ckSVG(){
  let tk='',nu='',ml='';
  for(let i=0;i<60;i++){const big=i%5===0,a=i*Math.PI/30,r1=big?83:87.5,r2=93;
    tk+=`<line class="${big?'tk5':'tk1'}" data-tk="${i}" x1="${(r1*Math.sin(a)).toFixed(2)}" y1="${(-r1*Math.cos(a)).toFixed(2)}" x2="${(r2*Math.sin(a)).toFixed(2)}" y2="${(-r2*Math.cos(a)).toFixed(2)}"/>`;}
  for(let n=1;n<=12;n++){const a=n*Math.PI/6,x=(68*Math.sin(a)).toFixed(2),y=-68*Math.cos(a);
    nu+=`<g class="ck-n" data-n="${n}"><circle class="ck-nb" cx="${x}" cy="${y.toFixed(2)}" r="15.5"/><text x="${x}" y="${(y+8).toFixed(2)}" text-anchor="middle">${n}</text></g>`;
    ml+=`<text class="ck-ml${n===12?' m60':''}" x="${(119*Math.sin(a)).toFixed(2)}" y="${(-119*Math.cos(a)+5).toFixed(2)}" text-anchor="middle">${n*5}</text>`;}
  return `<svg class="ck-svg" viewBox="-140 -140 280 280" aria-hidden="true">`+
    `<g class="ck-mls">${ml}</g>`+
    `<circle r="105" cy="4" fill="#EBC3CC"/><circle r="105" class="ck-rim"/><circle r="96" class="ck-face"/>`+
    `<g class="ck-arc"></g><g class="ck-tks">${tk}</g><g class="ck-nus">${nu}</g>`+
    `<g class="hand h-short" data-hand="short"><line class="hit" x1="0" y1="10" x2="0" y2="-50"/><path class="hs" d="M-6 12L-4.2 -42Q0 -52 4.2 -42L6 12Q0 17 -6 12Z"/><circle class="knob" cy="-40" r="8"/></g>`+
    `<g class="hand h-long" data-hand="long"><line class="hit" x1="0" y1="12" x2="0" y2="-86"/><path class="hl" d="M-3.8 14L-2.6 -78Q0 -88 2.6 -78L3.8 14Q0 18 -3.8 14Z"/><circle class="knob" cy="-78" r="8"/></g>`+
    `<circle r="7.5" fill="#4A2D2B"/><circle r="2.8" fill="#E2B54A"/>`+
    `<g class="ck-hops"></g></svg>`;
}
function miniCk(t,noShort){
  let d='';for(let n=0;n<12;n++){const r=n*Math.PI/6;d+=`<circle cx="${(30*Math.sin(r)).toFixed(1)}" cy="${(-30*Math.cos(r)).toFixed(1)}" r="${n%3===0?2.6:1.6}" fill="#C9AFAB"/>`;}
  return `<svg class="mini" viewBox="-44 -44 88 88" aria-hidden="true"><circle r="40" cy="2" fill="#EBC3CC"/><circle r="40" fill="#F6C2CF"/><circle r="35" fill="#FFFDF9"/>${d}`+
    (noShort?'':`<line x1="0" y1="3" x2="0" y2="-18" stroke="${CK_H}" stroke-width="5" stroke-linecap="round" transform="rotate(${t/2})"/>`)+
    `<line x1="0" y1="4" x2="0" y2="-28" stroke="${CK_M}" stroke-width="3.2" stroke-linecap="round" transform="rotate(${t*6})"/><circle r="3.4" fill="#4A2D2B"/></svg>`;
}
// はり つき とけい（うごかせる）。 t ＝ 12じからの ふん（0〜719）
function mountClock(host,o){
  host.classList.add('ck');host.innerHTML=ckSVG();
  const svg=host.querySelector('svg'),hS=svg.querySelector('.h-short'),hL=svg.querySelector('.h-long');
  const C={t:0,o:{},od:null};let dg=null,lastTick=0;
  function draw(){hL.setAttribute('transform',`rotate(${(C.t*6).toFixed(2)})`);hS.setAttribute('transform',`rotate(${(C.t/2).toFixed(2)})`);if(C.od)C.od(C.t);}
  C.opts=p=>{Object.assign(C.o,p);const q=C.o,d=q.drag,cl=host.classList;
    cl.toggle('no-short',q.short===false);cl.toggle('no-long',q.long===false);cl.toggle('ml',!!q.labels);
    cl.toggle('glow-short',q.glow==='short'||q.glow==='both');cl.toggle('glow-long',q.glow==='long'||q.glow==='both');
    cl.toggle('drag-long',!!(d&&d.long));cl.toggle('drag-short',!!(d&&d.short));return C;};
  C.set=t=>{C.t=t;draw();return C;};
  C.get=()=>mod(Math.round(C.t),720);
  C.onDraw=fn=>{C.od=fn;draw();return C;};
  C.tween=(to,ms)=>new Promise(res=>{
    if(REDUCED||!ms){C.t=to;draw();C.t=mod(to,720);res();return;}
    const from=C.t,t0=performance.now();
    const f=now=>{if(!svg.isConnected){res();return;}const k=Math.min(1,(now-t0)/ms),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;C.t=from+(to-from)*e;draw();if(k<1)requestAnimationFrame(f);else{C.t=mod(to,720);res();}};
    requestAnimationFrame(f);});
  C.hi=(ns,cls,keep)=>{cls=cls||'hi';if(!keep)svg.querySelectorAll('.ck-n').forEach(g=>g.classList.remove('hi','hi2'));(ns||[]).forEach(n=>{const g=svg.querySelector(`.ck-n[data-n="${n}"]`);if(g)g.classList.add(cls);});return C;};
  C.ml=k=>{const e=svg.querySelectorAll('.ck-ml')[k-1];if(e)e.classList.add('on');return C;};
  C.ticks=(a,b)=>{svg.querySelectorAll('.ck-tks line').forEach(l=>{const i=+l.dataset.tk;l.classList.toggle('hi',b!=null&&i>=a&&i<=b);});return C;};
  C.wedge=(a1,a2,cls)=>{svg.querySelector('.ck-arc').innerHTML=a2>a1?`<path class="wedge ${cls||''}" d="${ckWedge(a1,a2,95)}"/>`:'';return C;};
  C.hops=(items,stag,cls)=>{
    const g=svg.querySelector('.ck-hops'),R=109;g.setAttribute('class','ck-hops '+(cls||''));
    g.innerHTML=items.map((it,j)=>{const mid=(it.a1+it.a2)/2*Math.PI/180,ea=(it.a2-4)*Math.PI/180;
      return `<g class="hop-g" style="animation-delay:${j*(stag||0)}ms"><path class="hop" d="${ckArc(it.a1+4,it.a2-4,R)}"/><circle class="hop-d" cx="${(R*Math.sin(ea)).toFixed(1)}" cy="${(-R*Math.cos(ea)).toFixed(1)}" r="3.4"/><text class="hop-t" x="${(126*Math.sin(mid)).toFixed(1)}" y="${(-126*Math.cos(mid)+5).toFixed(1)}" text-anchor="middle">${it.lb}</text></g>`;}).join('');
    host.classList.toggle('hopping',items.length>0);
    if(stag)items.forEach((_,j)=>later(()=>{if(svg.isConnected)sfx('tap',j);},j*stag+60));
    return C;};
  const P=e=>{const m=svg.getScreenCTM();if(!m)return {a:0,r:0};const p=new DOMPoint(e.clientX,e.clientY).matrixTransform(m.inverse());let a=Math.atan2(p.x,-p.y)*180/Math.PI;if(a<0)a+=360;return {a,r:Math.hypot(p.x,p.y)};};
  function apply(nt){nt=mod(nt,720);if(nt!==mod(Math.round(C.t),720)){C.t=nt;draw();const n=performance.now();if(n-lastTick>28){sfx('tick');lastTick=n;}}}
  function moveTo(p){const d=C.o.drag;if(!d||!dg)return;
    if(dg.hand==='long'){const raw=p.a/6;dg.raw+=nrm(raw-dg.last,60);dg.last=raw;const sn=d.snap||5;apply(Math.round(dg.raw/sn)*sn);}
    else{const m=mod(Math.round(C.t),60);apply(Math.round((p.a*2-m)/60)*60+m);}}
  svg.addEventListener('pointerdown',e=>{
    const d=C.o.drag;if(!d||e.button>0)return;
    const p=P(e);if(p.r>128)return;
    // りょうほう うごかせる ときは、まんなかに ちかい ところ＝みじかい はり、そとがわ＝ながい はり
    const h=d.long&&d.short?(p.r>60?'long':'short'):d.long?'long':d.short?'short':null;
    if(!h)return;
    e.preventDefault();try{svg.setPointerCapture(e.pointerId);}catch(_){}
    const cur=Math.round(C.t);C.t=cur;
    dg={hand:h,last:p.a/6,raw:cur+nrm(p.a/6-mod(cur,60),60)};
    host.classList.add('dragging');moveTo(p);});
  svg.addEventListener('pointermove',e=>{if(dg){e.preventDefault();moveTo(P(e));}});
  const up=()=>{if(dg){dg=null;host.classList.remove('dragging');}};
  svg.addEventListener('pointerup',up);svg.addEventListener('pointercancel',up);svg.addEventListener('lostpointercapture',up);
  C.nudge=(hand,dir)=>{const d=C.o.drag;if(!d||!d[hand])return;const cur=Math.round(C.t);apply(hand==='long'?cur+dir*(d.snap||5):cur+dir*60);};
  C.opts(o||{});C.set((o&&o.t)||0);
  return C;
}
// 5とびの ジャンプ（ながい はり）／ 1じかんの ジャンプ（みじかい はり）
function hopsMin(from,to,cum){const a=[];for(let m=from;m<to;m+=5)a.push({a1:m*6,a2:(m+5)*6,lb:cum?m+5-from:5});return a;}
function hopsHour(H,K,cum){const a=[];for(let j=0;j<K-H;j++)a.push({a1:(H+j)*30,a2:(H+j+1)*30,lb:cum?j+1:1});return a;}

/* ---------- そら・ものさし ---------- */
const CK_SUN='<svg viewBox="-20 -20 40 40"><g stroke="#F2A93B" stroke-width="2.6" stroke-linecap="round">'+[0,45,90,135,180,225,270,315].map(a=>`<line x1="0" y1="-14.5" x2="0" y2="-18.5" transform="rotate(${a})"/>`).join('')+'</g><circle r="10.5" fill="#F6C443" stroke="#F2A93B" stroke-width="1.5"/></svg>';
const CK_MOON='<svg viewBox="-20 -20 40 40"><path d="M5 -15A15 15 0 1 0 13 8A11.5 11.5 0 1 1 5 -15Z" fill="#F6E7A6"/></svg>';
function ckPhase(h){return h>=5&&h<8?'dawn':h>=8&&h<16?'day':h>=16&&h<19?'eve':'night';}
function skyHTML(h24,lb,ci,size){
  const ph=ckPhase(h24);let orb;
  if(ph==='night')orb=`<span class="orb" style="left:74%;top:9px">${CK_MOON}</span><i class="star" style="left:16%;top:14px"></i><i class="star" style="left:40%;top:30px"></i><i class="star" style="left:56%;top:10px"></i><i class="star" style="left:90%;top:36px"></i>`;
  else{const k=Math.min(1,Math.max(0,(h24-5)/14));orb=`<span class="orb" style="left:${(10+k*80).toFixed(0)}%;top:${(36-Math.sin(Math.PI*k)*30).toFixed(0)}px">${CK_SUN}</span>`;}
  return `<div class="sky ${ph}"><div class="sky-top">${orb}</div><div data-ck="${ci}" style="--ck:${size||150}px"></div>${lb?`<span class="sky-lb">${lb}</span>`:''}</div>`;
}
function ribbonHTML(){
  const x=h=>20+h/24*560;
  const lb=[[0,'よる 12じ','start'],[6,'あさ 6じ','middle'],[12,'しょうご','middle'],[18,'ゆうがた 6じ','middle'],[24,'よる 12じ','end']];
  return `<svg class="ribbon" viewBox="0 0 600 112" aria-hidden="true"><defs><linearGradient id="ckRbg" x1="0" x2="1">`+
    `<stop offset="0" stop-color="#2F3A66"/><stop offset=".19" stop-color="#3A4778"/><stop offset=".26" stop-color="#FFC9A0"/><stop offset=".34" stop-color="#A9D8FF"/><stop offset=".66" stop-color="#A9D8FF"/><stop offset=".74" stop-color="#F39A82"/><stop offset=".81" stop-color="#3A4778"/><stop offset="1" stop-color="#2F3A66"/></linearGradient></defs>`+
    `<g class="rb-am"><path class="rb-br" d="M${x(0)+4} 34V26H${x(12)-6}V34"/><text class="rb-ap" x="${x(6)}" y="19" text-anchor="middle">ごぜん</text></g>`+
    `<g class="rb-pm"><path class="rb-br" d="M${x(12)+6} 34V26H${x(24)-4}V34"/><text class="rb-ap" x="${x(18)}" y="19" text-anchor="middle">ごご</text></g>`+
    `<rect x="20" y="40" width="560" height="28" rx="14" fill="url(#ckRbg)"/>`+
    `<line class="rb-noon" x1="${x(12)}" y1="32" x2="${x(12)}" y2="76"/>`+
    lb.map(([h,t,an])=>`<text class="rb-lb${h===12?' n':''}" x="${x(h)}" y="96" text-anchor="${an}">${t}</text>`).join('')+
    `<circle class="rb-mk" cx="${x(0)}" cy="54" r="10"/></svg>`;
}
function tlineSVG(s,e,ap){
  const h0=Math.floor(s/60),h1=Math.ceil(e/60),n=h1-h0,W=n<=3?112:94,Pd=48,w=n*W+Pd*2,X=m=>Pd+(m-h0*60)/60*W;
  let g=`<rect x="${Pd}" y="44" width="${n*W}" height="20" rx="10" fill="#F4EAEC"/><rect class="tl-band" x="${X(s)}" y="44" width="${X(e)-X(s)}" height="20" rx="8"/>`;
  for(let k=0;k<=n;k++){const x=Pd+k*W,hh=h0+k;
    g+=`<line class="tl-tk" x1="${x}" y1="38" x2="${x}" y2="70"/>`;
    if(k<n)g+=`<line class="tl-tk2" x1="${x+W/2}" y1="46" x2="${x+W/2}" y2="62"/>`;
    const lab=ap?(hh===12?'しょうご':(hh<12?'ごぜん':'ごご')+((hh%12)||12)+'じ'):(((hh%12)||12)+'じ');
    g+=`<text class="tl-lb${ap&&hh===12?' noon':''}" x="${x}" y="90" text-anchor="middle">${lab}</text>`;
    if(ap&&hh===12)g+=`<line class="tl-noon" x1="${x}" y1="30" x2="${x}" y2="74"/>`;}
  let cur=s,j=0;
  while(cur<e){const nx=Math.min(e,cur%60?cur+60-cur%60:cur+60),x1=X(cur),x2=X(nx),mid=(x1+x2)/2,len=nx-cur;
    g+=`<g class="tl-hop" style="animation-delay:${j*160}ms"><path class="tl-arc" d="M${(x1+4).toFixed(1)} 40Q${mid.toFixed(1)} 12 ${(x2-4).toFixed(1)} 40"/><text class="tl-ht" x="${mid.toFixed(1)}" y="19" text-anchor="middle">${len===60?'1じかん':len+fun(len)}</text></g>`;
    cur=nx;j++;}
  return `<svg class="tl" viewBox="0 0 ${w} 100" style="width:min(100%,${Math.round(w*1.35)}px)" aria-hidden="true">${g}</svg>`;
}
function durView(s,e,ap,tl){
  const lb=m=>ap?apT(m):tTxt(m,true);
  return `<div class="dur"><div class="dur-c"><span class="dur-k">はじめ</span><div data-ck="0" style="--ck:230px"></div><span class="dur-t">${lb(s)}</span></div><span class="dur-ar" aria-hidden="true">▶</span><div class="dur-c"><span class="dur-k">おわり</span><div data-ck="1" style="--ck:230px"></div><span class="dur-t">${lb(e)}</span></div></div><div class="tl-host">${tl?tlineSVG(s,e,ap):''}</div>`;
}
function seqView(items){return `<div class="seq">${items.map((x,j)=>(j?'<span class="seq-ar">+5</span>':'')+(x==='□'?'<span class="slot" data-slot="a"></span>':`<span class="seq-n">${x}</span>`)).join('')}</div>`;}

/* ---------- もんだい ---------- */
const h12s=()=>shuffle([1,2,3,4,5,6,7,8,9,10,11,12]);
function genC1(){
  const hs=h12s();let k=0;const nx=()=>hs[k++%12];
  const read=g=>{const h=nx(),t=h*60%720;return {kind:'read',
    prompt:g?'<span class="cc-h">みじかい はり</span>は、どの すうじを さして いる？':'なんじ かな？',voice:g?'短い針は、どの 数字を さして いる？':'何時 かな？',
    clocks:[{t,glow:g?'short':null}],legend:true,fields:[{id:'h',ans:h}],tpl:[{f:'h'},{u:'じ',c:'uh'}],
    hint(c){const C=c.ck[0];C.hi([h]);C.hi([12],'hi2',true);C.opts({glow:'short'});return `<span class="cc-m">ながい はり</span>は 12。<br><span class="cc-h">みじかい はり</span>が <b>${h}</b> を さして いるね。`;},
    ansTxt:`${h}じ`,ansVo:`${h}時`};};
  const set=()=>{const h=nx(),t=h*60%720;let s;do{s=rnd(1,12);}while(s===h);return {kind:'set',
    prompt:`<b>${h}じ</b>に してね。`,voice:`${h}時に してね`,clocks:[{t:s*60%720}],legend:true,
    drag:{short:true},target:t,check:'full',sub:'<span class="cc-h">みじかい はり</span>を つかんで まわしてね。',
    hint(c){c.ck[0].hi([h],'hi2');return `<span class="cc-h">みじかい はり</span>を <b>${h}</b> に あわせよう。`;},
    ansTxt:`${h}じ`,ansVo:`${h}時`};};
  return [read(true),read(true),read(),read(),read(),set(),set(),set(),read(),set()];
}
function genC2(){
  const hs=h12s();let k=0;const nx=()=>hs[k++%12];
  const hintHalf=(c,h)=>{const C=c.ck[0],h2=h%12+1;C.hi([h]);C.hi([h2],'hi2',true);C.opts({glow:'short'});return `<span class="cc-h">みじかい はり</span>は ${h}と ${h2}の あいだ。<br>まだ ${h2}に ついて いないから <b>${h}じはん</b>。`;};
  const hintOn=(c,h)=>{const C=c.ck[0];C.hi([h]);C.hi([12],'hi2',true);C.opts({glow:'both'});return `<span class="cc-m">ながい はり</span>が 12 → ちょうど。<br><span class="cc-h">みじかい はり</span>が ${h} → <b>${h}じ</b>。`;};
  const read=g=>{const h=nx(),t=(h*60+30)%720;return {kind:'read',
    prompt:g?'<span class="cc-m">ながい はり</span>が 6 → 「はん」。<br><span class="cc-h">みじかい はり</span>は？':'なんじはん かな？',voice:g?'長い針が 6だから、はん。短い針は？':'何時半 かな？',
    clocks:[{t,glow:g?'short':null}],legend:true,fields:[{id:'h',ans:h}],tpl:[{f:'h'},{u:'じはん',c:'uh'}],
    hint:c=>hintHalf(c,h),ansTxt:`${h}じはん`,ansVo:`${h}時半`};};
  const ch=half=>{const h=nx(),t=(h*60+(half?30:0))%720,h2=h%12+1,hp=h===1?12:h-1;
    const o=half?[`${h}じはん`,`${h2}じはん`,`${h}じ`]:[`${h}じ`,`${h}じはん`,`${hp}じはん`];
    const sh=shuffle(o.map((x,j)=>({x,j})));
    return {kind:'choice',prompt:'この とけいは どれ？',voice:'この 時計は どれ？',clocks:[{t}],legend:true,
      options:sh.map(z=>z.x),correct:sh.findIndex(z=>z.j===0),hint:c=>half?hintHalf(c,h):hintOn(c,h),
      ansTxt:o[0],ansVo:half?`${h}時半`:`${h}時`};};
  const set=half=>{const h=nx(),t=(h*60+(half?30:0))%720;let s;do{s=rnd(0,23)*30;}while(s===t);
    return {kind:'set',prompt:`<b>${half?h+'じはん':h+'じ'}</b>に してね。`,voice:`${half?h+'時半':h+'時'}に してね`,clocks:[{t:s}],legend:true,
      drag:{long:true,short:true,snap:30},target:t,check:'full',
      hint(c){c.ck[0].hi([h],'hi2');return half?`<span class="cc-m">ながい はり</span>は 6。<br><span class="cc-h">みじかい はり</span>は ${h}と ${h%12+1}の あいだ。`:`<span class="cc-m">ながい はり</span>は 12。<br><span class="cc-h">みじかい はり</span>は ${h}。`;},
      ansTxt:half?`${h}じはん`:`${h}じ`,ansVo:half?`${h}時半`:`${h}時`};};
  return [read(true),read(true),ch(true),ch(false),set(true),set(false),set(true),read(false),ch(true),set(false)];
}
function genC3(){
  const ms=shuffle([5,10,15,20,25,30,35,40,45,50,55]);let k=0;const nm=()=>ms[k++%ms.length];
  const sq=gap=>{const s=rnd(1,6)*5,arr=gap?[s,s+5,'□',s+15,s+20]:[s,s+5,s+10,'□'],ans=gap?s+10:s+15,prev=ans-5;
    return {kind:'read',prompt:'5ずつ かぞえよう。<br>□に はいる かずは？',voice:'5ずつ 数えよう。しかくに 入る 数は？',view:seqView(arr),
      fields:[{id:'a',ans}],tpl:[],hint(){return `5ずつ ふえて いくよ。<br>${prev}の つぎは？`;},ansTxt:String(ans),ansVo:String(ans)};};
  const rmin=labels=>{const m=nm(),t=rnd(1,12)*60+m;
    return {kind:'read',prompt:'<span class="cc-m">ながい はり</span>は なんぷん？',voice:'長い針は 何分？',clocks:[{t,short:false,labels,glow:'long'}],
      fields:[{id:'m',ans:m}],tpl:[{f:'m'},{u:fun(m),c:'um'}],
      hint(c){c.ck[0].hops(hopsMin(0,m,false),200);return '12から ながい はりまで、<br>5とびで かぞえよう。5、10、15…';},
      expl(c){c.ck[0].hops(hopsMin(0,m,true),100);},ansTxt:`${m}${fun(m)}`,ansVo:`${m}分`};};
  const smin=()=>{const m=nm();let s;do{s=rnd(1,11)*5;}while(s===m);
    return {kind:'set',prompt:`<span class="cc-m">ながい はり</span>を <b>${m}${fun(m)}</b>に してね。`,voice:`長い針を ${m}分に してね`,clocks:[{t:s,short:false}],
      drag:{long:true,snap:5},target:m,check:'min',sub:'<span class="cc-m">ながい はり</span>を つかんで まわしてね。',
      hint(c){c.ck[0].opts({labels:true});c.ck[0].hi([m/5],'hi2');return `5とびで かぞえて、すうじの <b>${m/5}</b> の ところ。`;},ansTxt:`${m}${fun(m)}`,ansVo:`${m}分`};};
  return [sq(false),sq(true),rmin(true),rmin(true),rmin(false),rmin(false),rmin(false),smin(),smin(),rmin(false)];
}
function genC4(){
  const pickT=pit=>{const h=rnd(1,12),m=pit?pick([40,45,50,55]):rnd(1,7)*5;return {h,m,t:(h*60+m)%720};};
  const r5=(labels,pit)=>{const {h,m,t}=pickT(pit),h2=h%12+1;
    return {kind:'read',prompt:'なんじ なんぷん？',voice:'何時 何分？',clocks:[{t,labels}],legend:true,
      fields:[{id:'h',ans:h},{id:'m',ans:m}],tpl:[{f:'h'},{u:'じ',c:'uh'},{f:'m'},{u:fun(m),c:'um'}],
      hint(c){const C=c.ck[0];C.opts({labels:true,glow:'both'});C.hi([h]);if(m>=30)C.hi([h2],'hi2',true);
        return `<span class="cc-h">みじかい はり</span>は ${h}を すぎた ところ → <b>${h}じ</b>。${m>=30?`<br>${h2}には まだ ついて いないよ。`:''}<br><span class="cc-m">ながい はり</span>は そとの あおい すうじ。`;},
      ansTxt:tTxt(t),ansVo:tVo(t)};};
  const r1=()=>{const h=rnd(1,12);let m;do{m=rnd(6,59);}while(m%5===0);const t=(h*60+m)%720,f5=m-m%5,seqs=[];for(let x=f5+1;x<=m;x++)seqs.push(x);
    return {kind:'read',prompt:'なんじ なんぷん？',voice:'何時 何分？',clocks:[{t}],legend:true,
      fields:[{id:'h',ans:h},{id:'m',ans:m}],tpl:[{f:'h'},{u:'じ',c:'uh'},{f:'m'},{u:fun(m),c:'um'}],
      hint(c){const C=c.ck[0];C.opts({labels:true,glow:'long'});C.ticks(f5,m);C.hi([h]);return `<b>${h}じ</b>。ながい はりは ${f5}${fun(f5)}を すぎて、<br>ちいさい めもりを 1つずつ。${seqs.join('、')}`;},
      ansTxt:tTxt(t),ansVo:tVo(t)};};
  const st=snap=>{const h=rnd(1,12);let m;if(snap===5)m=rnd(1,11)*5;else do{m=rnd(6,59);}while(m%5===0);
    const t=(h*60+m)%720,h2=h%12+1;let s;do{s=rnd(0,143)*5;}while(Math.abs(nrm(s-t,720))<60);
    return {kind:'set',prompt:`<b>${tTxt(t)}</b>に してね。`,voice:`${tVo(t)}に してね`,clocks:[{t:s}],legend:true,
      drag:{long:true,short:true,snap},target:t,check:'full',
      hint(c){const C=c.ck[0];C.opts({labels:true});C.hi([h],'hi2');if(snap===1)C.ticks(m-m%5,m);return `<span class="cc-m">ながい はり</span>を ${m}${fun(m)}に、<br><span class="cc-h">みじかい はり</span>は ${h}と ${h2}の あいだに。`;},
      ansTxt:tTxt(t),ansVo:tVo(t)};};
  return [r5(true,false),r5(true,true),r5(false,false),r5(false,true),st(5),st(5),r1(),r1(),r1(),st(1)];
}
const CK_DAY=[{h:6,lb:'おきる'},{h:7,lb:'あさごはん'},{h:9,lb:'おでかけ'},{h:10,lb:'こうえんで あそぶ'},{h:11,lb:'おかいもの'},{h:13,lb:'おひるね'},{h:15,lb:'おやつ'},{h:17,lb:'ゆうやけ'},{h:18,lb:'ばんごはん'},{h:19,lb:'おふろ'},{h:20,lb:'ねる じかん'}];
function genC5(){
  const am=shuffle(CK_DAY.filter(e=>e.h<12)),pm=shuffle(CK_DAY.filter(e=>e.h>12));let ai=0,pi=0;
  const ev=isAm=>isAm?am[ai++%am.length]:pm[pi++%pm.length];
  const A=(isAm,three)=>{const e=ev(isAm),h=e.h,op=h<12?h+12:h-12,o=[apTxt(h),apTxt(op)];
    if(three){let w;do{w=rnd(1,11);}while(w===h%12);o.push(apTxt((h<12?0:12)+w));}
    const sh=shuffle(o.map((x,j)=>({x,j})));
    return {kind:'choice',prompt:`<b>${e.lb}</b>の じかん。<br>ごぜん？ ごご？`,voice:`${e.lb}の 時間。午前？ 午後？`,
      view:skyHTML(h,e.lb,0,240),clocks:[{t:(h%12)*60}],options:sh.map(z=>z.x),correct:sh.findIndex(z=>z.j===0),
      hint(c){c.ck[0].hi([h%12]);return `ひるの 12じより まえは <b>ごぜん</b>、<br>あとは <b>ごご</b>。<br>${e.lb}は ${h<12?'ひるより まえ':'ひるより あと'}だね。`;},
      ansTxt:apTxt(h),ansVo:apVo(h)};};
  const B=()=>{const h=pick([6,7,8,9]),askAm=Math.random()<.5,pair=shuffle([h,h+12]),tgt=askAm?h:h+12;
    return {kind:'choice',optIn:'view',n:2,prompt:`<b>${apTxt(tgt)}</b>は どっち？`,voice:`${apVo(tgt)}は どっち？`,
      view:`<div class="opt-row">${pair.map((x,j)=>`<button class="opt-card" data-opt="${j}"><span class="cp-k">${j+1}</span>${skyHTML(x,'',j,200)}</button>`).join('')}</div>`,
      clocks:pair.map(x=>({t:(x%12)*60})),correct:pair.indexOf(tgt),
      hint(){return `とけいは どちらも ${h}じ。<br>${askAm?'あさ':'よる'}の ほうが <b>${askAm?'ごぜん':'ごご'}</b>だよ。`;},
      ansTxt:apTxt(tgt),ansVo:apVo(tgt)};};
  const C3=()=>{const arr=shuffle([12,0,15]);
    return {kind:'choice',optIn:'view',n:3,prompt:'<b>しょうご</b>は どれ？',voice:'正午は どれ？',
      view:`<div class="opt-row">${arr.map((x,j)=>`<button class="opt-card" data-opt="${j}"><span class="cp-k">${j+1}</span>${skyHTML(x,'',j,175)}</button>`).join('')}</div>`,
      clocks:arr.map(x=>({t:(x%12)*60})),correct:arr.indexOf(12),
      hint(){return 'しょうごは <b>ひるの 12じ</b>。<br>おひさまが いちばん たかい ときだよ。';},ansTxt:'しょうご（ひるの 12じ）',ansVo:'正午。昼の12時'};};
  return [A(true),A(false),B(),A(false,true),C3(),A(true,true),B(),A(false,true),A(true,true),C3()];
}
function genC6(){
  const ms=shuffle([30,35,40,45,50,55,20,25]);let k=0;
  const rm=sc=>{const H=rnd(1,11),M=ms[k++%ms.length],t=H*60+M,H2=H+1,a=60-M;
    const show=(c,cum)=>{const C=c.ck[0];C.wedge(M*6,360);C.hops(hopsMin(M,60,cum),cum?120:0);C.hi([12],'hi2');C.opts({glow:'long'});};
    return {kind:'read',prompt:`いま <b>${tTxt(t)}</b>。<br><b>${H2}じ</b>まで あと なんぷん？`,voice:`今 ${tVo(t)}。${H2}時まで、あと何分？`,
      clocks:[{t}],setup:sc?c=>show(c,false):null,fields:[{id:'a',ans:a}],tpl:[{u:'あと',c:'pre'},{f:'a'},{u:fun(a),c:'um'}],
      hint(c){show(c,false);return `<span class="cc-m">ながい はり</span>が 12まで いくと ${H2}じ。<br>ジャンプ 1かいで 5ふん。5、10、15…`;},
      expl(c){show(c,true);},ansTxt:`あと ${a}${fun(a)}`,ansVo:`あと ${a}分`};};
  const rh=sc=>{const H=rnd(1,8),d=rnd(2,4),K=H+d,t=H*60;
    const show=(c,cum)=>{const C=c.ck[0];C.wedge(H*30,K*30,'sh');C.hops(hopsHour(H,K,cum),cum?160:0,'sh');C.hi([K],'hi2');C.opts({glow:'short'});};
    return {kind:'read',prompt:`いま <b>${H}じ</b>。<br><b>${K}じ</b>まで あと なんじかん？`,voice:`今 ${H}時。${K}時まで、あと何時間？`,
      clocks:[{t}],setup:sc?c=>show(c,false):null,fields:[{id:'a',ans:d}],tpl:[{u:'あと',c:'pre'},{f:'a'},{u:'じかん'}],
      hint(c){show(c,false);return `<span class="cc-h">みじかい はり</span>は 1じかんで すうじ 1つ。<br>${H}から ${K}まで、ジャンプは なんかい？`;},
      expl(c){show(c,true);},ansTxt:`あと ${d}じかん`,ansVo:`あと ${d}時間`};};
  return [rm(true),rm(true),rm(false),rm(false),rm(false),rh(true),rh(false),rh(false),rm(false),rh(false)];
}
function genC7(){
  const dq=(s,e,ap,tl)=>{const d=e-s,H=Math.floor(d/60),M=d%60,lb=m=>ap?apT(m):tTxt(m,true),vo=m=>ap?apV(m):tVo(m,true);
    const showTl=c=>{const h=c.card.querySelector('.tl-host');if(h&&!h.firstChild)h.innerHTML=tlineSVG(s,e,ap);};
    return {kind:'read',prompt:`<b>${lb(s)}</b> から <b>${lb(e)}</b> まで、<br>なんじかん？`,voice:`${vo(s)}から ${vo(e)}まで、何時間？`,
      view:durView(s,e,ap,tl),clocks:[{t:mod(s,720)},{t:mod(e,720)}],
      fields:M?[{id:'h',ans:H},{id:'m',ans:M}]:[{id:'h',ans:H}],
      tpl:M?[{f:'h'},{u:'じかん'},{f:'m'},{u:fun(M),c:'um'}]:[{f:'h'},{u:'じかん'}],
      hint(c){showTl(c);return 'じかんの ものさしで、<br>「1じかん」の まとまりを かぞえよう。'+(M?'<br>はんぶんは 30ぷん。':'')+(ap?'<br>しょうごを またいで いるよ。':'');},
      ansTxt:dTxt(d),ansVo:dVo(d)};};
  const whole=tl=>{const s=rnd(7,10)*60;return dq(s,s+rnd(1,3)*60,false,tl);};
  const halfE=tl=>{const s=rnd(8,10)*60;return dq(s,s+rnd(1,2)*60+30,false,tl);};
  const halfS=tl=>{const H=rnd(7,9);return dq(H*60+30,(H+rnd(2,3))*60,false,tl);};
  const noon=tl=>dq(rnd(9,11)*60,rnd(13,15)*60,true,tl);
  const noonHalf=()=>dq(rnd(10,11)*60,rnd(13,14)*60+30,true,true);
  return [whole(true),whole(true),whole(false),halfE(true),halfE(false),halfS(true),whole(false),noon(true),noon(false),noonHalf()];
}

/* ---------- おはなし（せつめい）---------- */
const CL1=[
  {text:'とけいには はりが 2ほん あるよ。<br><span class="cc-h">みじかい はり</span>と <span class="cc-m">ながい はり</span>。',voice:'時計には 針が 2本 あるよ。短い針と、長い針。',clocks:[{t:180}],legend:true,
   async run(c){const C=c.ck[0];await CKW(900);for(let r=0;r<2&&c.ok();r++){C.opts({glow:'short'});await CKW(1300);if(!c.ok())return;C.opts({glow:'long'});await CKW(1300);}if(c.ok())C.opts({glow:null});}},
  {text:'<span class="cc-m">ながい はり</span>が <b>12</b>に いる とき、<br><span class="cc-h">みじかい はり</span>が さす すうじが「なんじ」。',voice:'長い針が 12に いる とき、短い針が さす 数字が、何時。',clocks:[{t:60}],
   async run(c){const C=c.ck[0];C.opts({glow:'long'});C.hi([12],'hi2');await CKW(4200);for(let h=2;h<=3&&c.ok();h++){C.set(h*60);C.hi([h]);C.hi([12],'hi2',true);C.opts({glow:'short'});sfx('tick');say(h+'時');await CKW(1400);}}},
  {text:'これは <b>3じ</b>。<br><span class="cc-h">みじかい はり</span>を みて こたえよう。',voice:'これは 3時。短い針を見て、こたえよう。',clocks:[{t:180,glow:'short'}],run(c){c.ck[0].hi([3]);}}
];
const CL2=[
  {text:'<span class="cc-m">ながい はり</span>が ぐるっと はんぶん まわって <b>6</b>に きたら「はん」。',voice:'長い針が ぐるっと 半分 まわって、6に きたら、はん。',clocks:[{t:180}],legend:true,
   async run(c){const C=c.ck[0];await CKW(1600);if(!c.ok())return;C.wedge(0,180);await C.tween(210,2400);if(!c.ok())return;C.hi([6],'hi2');C.opts({glow:'long'});}},
  {text:'<span class="cc-h">みじかい はり</span>は 3と 4の あいだ。<br>まだ 4に ついて いないから <b>3じはん</b>。',voice:'短い針は 3と4の あいだ。まだ 4に ついていないから、3時半。',clocks:[{t:210,glow:'short'}],
   run(c){const C=c.ck[0];C.hi([3]);C.hi([4],'hi2',true);}}
];
const CL3=[
  {text:'<span class="cc-m">ながい はり</span>は 1しゅうで 60ぷん。<br>すうじ 1つで <b>5ふん</b> すすむよ。',voice:'長い針は 1周で 60分。数字 1つで 5分 すすむよ。',clocks:[{t:0,short:false}],
   async run(c){const C=c.ck[0];C.opts({glow:'long'});await CKW(3600);if(!c.ok())return;say('5、10、15、20、25、30、35、40、45、50、55、60');for(let k=1;k<=12&&c.ok();k++){await C.tween(k*5,430);if(!c.ok())return;C.ml(k);sfx('tap',k);await CKW(170);}}},
  {text:'<span class="cc-m">ながい はり</span>が <b>4</b>を さしたら、<br>5、10、15、20 で <b>20ぷん</b>。',voice:'長い針が 4を さしたら、5、10、15、20で、20分。',clocks:[{t:20,short:false,glow:'long'}],
   run(c){const C=c.ck[0];C.hi([4]);C.hops(hopsMin(0,20,true),650);}}
];
const CL4=[
  {text:'<span class="cc-h">みじかい はり</span>で「なんじ」、<br><span class="cc-m">ながい はり</span>で「なんぷん」。',voice:'短い針で 何時。長い針で 何分。',clocks:[{t:120}],legend:true,
   async run(c){const C=c.ck[0];await CKW(2600);if(!c.ok())return;C.opts({labels:true});await C.tween(145,1800);if(!c.ok())return;C.hi([2]);say('2時25分');}},
  {text:'<span class="cc-h">みじかい はり</span>は もうすぐ 3。<br>でも まだ ついて いないから「2じ」。<b>2じ 50ぷん</b>。',voice:'短い針は もうすぐ 3。でも まだ ついていないから 2時。2時50分。',clocks:[{t:145,labels:true}],
   async run(c){const C=c.ck[0];await C.tween(170,1800);if(!c.ok())return;C.hi([2]);C.hi([3],'hi2',true);C.opts({glow:'short'});}},
  {text:'ちいさい めもり 1つは <b>1ぷん</b>。<br>15から 16、17。<b>2じ 17ふん</b>。',voice:'小さい目盛り 1つは 1分。15から、16、17。2時17分。',clocks:[{t:137,labels:true}],
   async run(c){const C=c.ck[0];C.opts({glow:'long'});await CKW(3200);for(let m=15;m<=17&&c.ok();m++){C.ticks(15,m);sfx('tap',m);await CKW(650);}}}
];
const CL5V=`<div class="ls5"><div data-ck="0" style="--ck:220px"></div>${ribbonHTML()}</div>`;
const ckMk=(c,from)=>{const mk=c.card.querySelector('.rb-mk');c.ck[0].onDraw(t=>{if(mk)mk.setAttribute('cx',(20+Math.min(1440,Math.max(0,t+(from||0)))/1440*560).toFixed(1));});};
const CL5=[
  {text:'1にちは <b>24じかん</b>。<br><span class="cc-h">みじかい はり</span>は 1にちに 2かい まわるよ。',voice:'1日は 24時間。短い針は 1日に 2回 まわるよ。',view:CL5V,clocks:[{t:0,long:false}],
   async run(c){ckMk(c);await CKW(3200);if(!c.ok())return;await c.ck[0].tween(1440,7000);}},
  {text:'よるの 12じから ひるの 12じまでが <b>ごぜん</b>。',voice:'夜の12時から 昼の12時までが、午前。',view:CL5V,clocks:[{t:0,long:false}],
   async run(c){c.card.querySelector('.ribbon').classList.add('am');ckMk(c);await CKW(1800);if(!c.ok())return;await c.ck[0].tween(720,3600);}},
  {text:'ひるの 12じが <b>しょうご</b>。<br>そこから よるの 12じまでが <b>ごご</b>。',voice:'昼の12時が、正午。そこから 夜の12時までが、午後。',view:CL5V,clocks:[{t:0,long:false}],
   async run(c){const rb=c.card.querySelector('.ribbon');rb.classList.add('noon');ckMk(c,720);await CKW(2600);if(!c.ok())return;rb.classList.add('pm');await c.ck[0].tween(720,3600);}}
];
const CL6=[
  {text:'いま <b>3じ 40ぷん</b>。<br><span class="cc-m">ながい はり</span>が 12まで いくと <b>4じ</b>。',voice:'今 3時40分。長い針が 12まで いくと、4時。',clocks:[{t:220,glow:'long'}],
   async run(c){const C=c.ck[0];await CKW(2400);if(!c.ok())return;C.wedge(240,360);C.hi([12],'hi2');}},
  {text:'12まで 5とびで かぞえると、5、10、15、20。<br><b>あと 20ぷん</b>。',voice:'12まで 5とびで 数えると、5、10、15、20。あと 20分。',clocks:[{t:220,glow:'long'}],
   run(c){const C=c.ck[0];C.wedge(240,360);C.hops(hopsMin(40,60,true),650);}},
  {text:'<span class="cc-h">みじかい はり</span>は 1じかんで すうじ 1つ すすむ。<br>2じから 5じまでは <b>3じかん</b>。',voice:'短い針は 1時間で 数字 1つ すすむ。2時から 5時までは、3時間。',clocks:[{t:120,glow:'short'}],
   async run(c){const C=c.ck[0];C.wedge(60,150,'sh');C.hops(hopsHour(2,5,true),700,'sh');await CKW(3000);if(!c.ok())return;await C.tween(300,2600);}}
];
const CL7=[
  {text:'<span class="cc-m">ながい はり</span>が 1しゅう すると <b>1じかん</b>。<br><span class="cc-h">みじかい はり</span>は すうじ 1つ すすむ。',voice:'長い針が 1周 すると 1時間。短い針は 数字 1つ すすむ。',clocks:[{t:540}],legend:true,
   async run(c){const C=c.ck[0];await CKW(3400);if(!c.ok())return;await C.tween(600,3200);if(!c.ok())return;C.hi([10]);say('1時間');}},
  {text:'はんぶん まわると <b>30ぷん</b>。',voice:'半分 まわると 30分。',clocks:[{t:600}],
   async run(c){const C=c.ck[0];await CKW(1200);if(!c.ok())return;C.wedge(0,180);await C.tween(630,1800);}},
  {text:'じかんの ものさしで くらべよう。<br>9じから 11じはんまでは <b>2じかん 30ぷん</b>。',voice:'時間の ものさしで くらべよう。9時から 11時半までは、2時間30分。',view:durView(540,690,false,true),clocks:[{t:540},{t:690}]}
];
const CSTAGES=[
  {name:'なんじ',sub:'3じ',icon:180,gen:genC1,lesson:CL1},
  {name:'なんじはん',sub:'3じはん',icon:210,gen:genC2,lesson:CL2},
  {name:'5とびの ふん',sub:'5、10、15…',icon:20,noShort:true,gen:genC3,lesson:CL3},
  {name:'なんじ なんぷん',sub:'3じ 25ふん',icon:205,gen:genC4,lesson:CL4},
  {name:'ごぜん・ごご',sub:'しょうごって？',icon:0,gen:genC5,lesson:CL5},
  {name:'あと なんぷん',sub:'4じまで あと？',icon:220,gen:genC6,lesson:CL6},
  {name:'なんじかん',sub:'9じ → 11じ',icon:540,gen:genC7,lesson:CL7}
];

/* ---------- あそぶ ---------- */
function ckplay(cfg){
  const k=cfg.k,stg=CSTAGES[k];
  startSession();
  const queue=stg.gen(),res=[];
  let i=0,q=null,ctx=null,phase='q',LT=0;
  app.innerHTML=`<section class="ckplay">
    <div class="g-top">${tag(k+1,stg.name,'とけい')}<div class="g-top-r"><button class="chip" id="lsBtn">おはなし</button><div class="dots" id="dots"></div>${chipHTML()}</div></div>
    <div class="g-board ck-board"><div class="ck-card" id="card"></div><div class="g-side"><div class="bubble" id="bubble" aria-live="polite"></div><div class="ck-side" id="side"></div></div></div>
  </section>`;
  const card=$('#card'),alive=()=>card.isConnected;
  const bub=(h,v)=>{$('#bubble').innerHTML=h;if(v!==false)say(v==null?h:v);};
  const mount=defs=>[...card.querySelectorAll('[data-ck]')].map(el=>mountClock(el,(defs||[])[+el.dataset.ck]||{}));
  function dots(){$('#dots').innerHTML=queue.map((_,j)=>{const r=res[j];return `<span class="pd ${r?(r.first?'fast':r.ok?'done':'ng'):j===i&&phase!=='lesson'?'cur':''}"></span>`;}).join('');}
  CKDBG.get=()=>({q,i,phase,ctx,queue,res});

  function runLesson(after){
    const L=stg.lesson;let si=0;phase='lesson';dots();
    const finish=()=>{LT++;hush();after();};
    const show=()=>{
      const sl=L[si],tok=++LT;K=null;
      card.innerHTML=`<p class="ls-step">おはなし ${si+1} / ${L.length}</p><div class="ck-view">${sl.view||'<div data-ck="0"></div>'}</div>${sl.legend?CK_LEGEND:''}`;
      const c={ck:mount(sl.clocks),card,ok:()=>tok===LT&&alive()};
      bub(sl.text,sl.voice);
      $('#side').innerHTML=`<button class="big-btn" id="lsNext">${si<L.length-1?'つぎへ ▶':'やって みよう！'}</button>${si===0?'<button class="link-btn" id="lsSkip">とばす</button>':''}`;
      $('#lsNext').onclick=nx;const sk=$('#lsSkip');if(sk)sk.onclick=finish;
      K={enter:nx};
      if(sl.run)sl.run(c);
    };
    const nx=()=>{if(phase!=='lesson')return;si++;if(si<L.length)show();else finish();};
    show();
  }
  function doHint(prefix){
    if(!q||!q.hint||phase!=='q')return;
    const txt=q.hint(ctx)||'';
    bub((prefix||'<span class="soft">ヒント</span><br>')+txt);
  }
  function showQ(){
    phase='q';q=queue[i];q.wrong=0;q.revealed=false;K=null;dots();
    const tpl=q.tpl&&q.tpl.length?`<div class="ans-line">${q.tpl.map(t=>t.f?`<span class="slot" data-slot="${t.f}"></span>`:`<span class="u ${t.c||''}">${t.u}</span>`).join('')}</div>`:'';
    card.innerHTML=`<p class="ck-prompt">${q.prompt}</p><div class="ck-view">${q.view!=null?q.view:'<div data-ck="0"></div>'}</div>${q.legend?CK_LEGEND:''}${tpl}`;
    ctx={ck:mount(q.clocks),card};
    if(q.setup)q.setup(ctx);
    say(q.voice||q.prompt);
    if(q.kind==='read')qRead();else if(q.kind==='set')qSet();else qChoice();
  }
  function hintBtn(){return q.hint?'<button class="hint-btn" id="hintBtn">ヒント</button>':'';}
  function bindHint(){const hb=$('#hintBtn');if(hb)hb.onclick=()=>doHint();}
  function qRead(){
    $('#side').innerHTML=padHTML()+hintBtn();
    bindPad($('#side'));bindHint();
    bub('すうじで こたえてね。',false);
    let fi=0,fw=0;
    const el=id=>card.querySelector(`[data-slot="${id}"]`);
    const nextField=()=>{
      if(!alive()||phase!=='q')return;
      if(fi>=q.fields.length){done();return;}
      const fd=q.fields[fi];fw=0;
      const e=el(fd.id);e.className='slot active';e.textContent='';
      K=makeAnswer(String(fd.ans).length,b=>{const x=el(fd.id);if(x)x.textContent=b;},v=>{
        const x=el(fd.id);if(!x||!alive())return;
        if(v===fd.ans){K=null;x.className='slot ok';x.textContent=v;fi++;if(fi<q.fields.length)sfx('drop',fi);later(nextField,fi<q.fields.length?300:120);}
        else{q.wrong++;fw++;sfx('ng');x.classList.remove('ng');void x.offsetWidth;x.classList.add('ng');
          if(fw>=2){K=null;q.revealed=true;later(()=>{const y=el(fd.id);if(y){y.className='slot reveal';y.textContent=fd.ans;}fi++;later(nextField,700);},450);}
          else{doHint('<span class="soft">おしい！ もう いちど。</span><br>');const kk=K;later(()=>{if(kk===K&&K){K.unlock();const y=el(fd.id);if(y)y.className='slot active';}},450);}
        }});
      K.hint=()=>doHint();
    };
    nextField();
  }
  function qSet(){
    const C=ctx.ck[0],d=q.drag;C.opts({drag:d});
    $('#side').innerHTML=`<button class="big-btn ck-done" id="doneBtn">できた！</button>${hintBtn()}<p class="kb-hint">${d.short&&d.long?'はりの さきの まるを つかんで まわしてね<br>やじるしキー ← → で ながい はり、↑ ↓ で みじかい はり':'はりの さきの まるを つかんで まわしてね<br>やじるしキーでも うごかせるよ'}</p>`;
    bindHint();
    bub(q.sub||'はりを うごかして、できたら<br>「できた！」を おしてね。',false);
    const submit=()=>{
      if(!K||phase!=='q')return;
      const t=C.get(),tg=mod(q.target,720),ok=q.check==='min'?mod(t,60)===mod(tg,60):t===tg;
      if(ok){K=null;C.opts({drag:null});done();return;}
      q.wrong++;sfx('ng');const h=card.querySelector('.ck');if(h){h.classList.remove('ng');void h.offsetWidth;h.classList.add('ng');}
      if(q.wrong>=2){K=null;q.revealed=true;C.opts({drag:null});
        const to=q.check==='min'?C.t+nrm(mod(tg,60)-mod(C.t,60),60):C.t+nrm(tg-C.t,720);
        later(()=>C.tween(to,1100).then(()=>{if(alive()&&phase==='q')done();}),400);}
      else{const mOff=mod(t,60)!==mod(tg,60);
        doHint(`<span class="soft">おしい！</span> ${mOff?'<span class="cc-m">ながい はり</span>':'<span class="cc-h">みじかい はり</span>'}を よく みてね。<br>`);}
    };
    $('#doneBtn').onclick=submit;
    K={enter:submit,hint:()=>doHint(),arrow:dir=>{const v=(dir==='Right'||dir==='Up')?1:-1;
      if(dir==='Left'||dir==='Right')C.nudge(d.long?'long':'short',v);else C.nudge(d.short?'short':'long',v);}};
  }
  function qChoice(){
    const n=q.n||q.options.length;let over=false;
    $('#side').innerHTML=(q.optIn==='view'?'':`<div class="cpick">${q.options.map((o,j)=>`<button class="cp" data-opt="${j}"><span class="cp-k">${j+1}</span><span>${o}</span></button>`).join('')}</div>`)+
      hintBtn()+`<p class="kb-hint">${q.optIn==='view'?'えを おしてね。':''}${n===2?'1・2':'1・2・3'} の キーでも えらべるよ</p>`;
    bindHint();
    bub('えらんでね。',false);
    const btns=()=>[...app.querySelectorAll('[data-opt]')];
    const pickO=j=>{
      if(over||phase!=='q')return;const b=btns().filter(x=>+x.dataset.opt===j);if(!b.length||b[0].disabled)return;
      if(j===q.correct){over=true;K=null;b.forEach(x=>x.classList.add('ok'));done();}
      else{q.wrong++;sfx('ng');b.forEach(x=>{x.classList.add('ng');x.disabled=true;});
        if(q.wrong>=2){over=true;K=null;q.revealed=true;btns().filter(x=>+x.dataset.opt===q.correct).forEach(x=>x.classList.add('ok'));later(done,600);}
        else doHint('<span class="soft">おしい！</span><br>');}
    };
    btns().forEach(b=>b.addEventListener('click',()=>pickO(+b.dataset.opt)));
    K={digit:dg=>{const j=+dg-1;if(j>=0&&j<n)pickO(j);},hint:()=>doHint()};
  }
  function done(){
    if(!alive()||phase!=='q')return;K=null;phase='done';
    const ok=!q.revealed,first=q.wrong===0;
    res[i]={ok,first,re:!!q.re};dots();
    if(ok){
      addSweet();sfx(first?'fast':'ok');
      bub(`<span class="good">${pick(first?['せいかい！','ばっちり！','すごい！','ぴったり！']:['できたね！','せいかい！','よく できたね！'])}</span><br><span class="ans-say">${q.ansTxt}</span>`,q.ansVo);
      $('#side').innerHTML='';
      later(nextQ,first?1700:1900);
    }else{
      if(q.expl)q.expl(ctx);else if(q.hint)q.hint(ctx);
      if(!q.re){queue.splice(Math.min(queue.length,i+3),0,{...q,re:true});dots();}
      bub(`こたえは <span class="ans-say">${q.ansTxt}</span><br><span class="soft">あとで もう いちど でるよ。</span>`,`こたえは ${q.ansVo}`);
      $('#side').innerHTML='<button class="big-btn" id="nextBtn">つぎへ</button>';
      $('#nextBtn').onclick=nextQ;K={enter:nextQ};
    }
  }
  function nextQ(){if(phase==='next'||!alive())return;phase='next';K=null;i++;if(i<queue.length)showQ();else endSession();}
  function endSession(){
    const base=res.filter(r=>r&&!r.re),first=base.filter(r=>r.first).length,key='c'+(k+1);
    const r=S.clock[key]||(S.clock[key]={n:0,best:null,base:base.length});
    const prev=r.best;r.n=(+r.n||0)+1;r.base=base.length;r.last=md();
    const isBest=prev==null||first>prev;if(isBest)r.best=first;
    save();
    go('cresult',{k,res:res.filter(Boolean),first,base:base.length,prev,isBest});
  }
  $('#lsBtn').addEventListener('click',()=>{if(phase!=='q')return;clearTimers();runLesson(showQ);});
  const rec0=S.clock['c'+(k+1)];
  if(cfg.lesson||!rec0||!rec0.n)runLesson(showQ);else showQ();
}
function cresult(r){
  const stg=CSTAGES[r.k];
  const stars=r.res.map(x=>`<span class="rs ${x.first?'fast':x.ok?'ok':'ng'}">${x.first?'★':x.ok?'●':'○'}</span>`).join('');
  const opts=[{lb:'もう いちど',sub:`${r.k+1} ${stg.name}`,act:()=>go('ckplay',{k:r.k})}];
  if(r.k<CSTAGES.length-1)opts.push({lb:'つぎの とけいへ',sub:`${r.k+2} ${CSTAGES[r.k+1].name}`,act:()=>go('ckplay',{k:r.k+1})});
  opts.push({lb:'おはなしから やる',sub:`${r.k+1} ${stg.name}`,act:()=>go('ckplay',{k:r.k,lesson:true})});
  opts.push(END);
  app.innerHTML=`<section class="result ckres">
    <div class="res-sign"><span class="sticker">${r.k+1}</span><b>${stg.name} クリア！</b></div>
    <div class="res-stars">${stars}</div>
    <p class="res-num">1かいで せいかい <b>${r.first}</b> / ${r.base}もん</p>
    ${r.isBest&&r.prev!=null?'<div class="best-badge">さいこう きろく！</div>':''}
    ${rewardHTML()}
    ${askNext(opts)}
  </section>`;
  bindNext(opts);
  celebrateClear();
  if(r.isBest&&r.prev!=null)later(()=>sfx('stamp'),900);
  say('さいごまで できたね！ つぎは どうしたい？');
  runReward();
}
function ckHomeHTML(){
  return `<h2 class="play-h">とけいで あそぶ</h2><div class="csteps">${CSTAGES.map((s,i)=>{
    const r=S.clock['c'+(i+1)],base=(r&&r.base)||10;
    const b=r&&r.n?(r.best>=base?'<span class="ckb-best full">★ ぜんぶ 1かいで せいかい</span>':`<span class="ckb-best">さいこう ${r.best||0} / ${base}</span>`):'<span class="ckb-best none">まだ</span>';
    return `<button class="ckb" data-ckgo="${i}"><span class="sticker" aria-hidden="true">${i+1}</span>${miniCk(s.icon,s.noShort)}<span class="ckb-name">${s.name}</span><span class="ckb-sub">${s.sub}</span>${b}</button>`;}).join('')}</div>`;
}
function ckRecHTML(){
  const rows=CSTAGES.map((s,i)=>{const r=S.clock['c'+(i+1)];return `<tr><td>${i+1} ${s.name}</td><td class="num">${r&&r.n?r.n+'かい':'—'}</td><td class="num">${r&&r.n?(r.best||0)+' / '+(r.base||10):'—'}</td><td class="num">${r&&r.last?r.last:'—'}</td></tr>`;}).join('');
  return `<div class="panel" style="margin-top:22px"><h2>とけいの きろく</h2><table class="tlog"><thead><tr><th>とけい</th><th>あそんだ かず</th><th>1かいで せいかい（さいこう）</th><th>さいごに あそんだ ひ</th></tr></thead><tbody>${rows}</tbody></table></div>`;
}
function ckParentHTML(){
  return `<h3>とけい（7ステップ）</h3>
    <p>1 なんじ → 2 なんじはん → 3 5とびの分 → 4 なんじなんぷん（5分きざみ・1分きざみ）→ 5 午前・正午・午後 → 6 〇時まであと何分（何時間）→ 7 〇時から◆時まで何時間（何時間30分・正午をまたぐ時間も）。各10問です。</p>
    <p>時計を読んで数字で答える問題、針を動かして時刻に合わせる問題（マウスでドラッグ／矢印キー）、えらぶ問題がまざります。短い針はピンク＝「じ」、長い針は青＝「ふん」で色をそろえています。</p>
    <p>はじめて遊ぶステップは、最初に「おはなし」（やり方の説明）が流れます。1回目にまちがえるとヒントが出て、2回まちがえると答えを見せ、その問題はあとでもう一度出ます。正解するとおかしが1こ箱に入ります（計算と同じ箱・ずかんです）。</p>`;
}
