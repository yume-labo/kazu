// はやわざ：10をつくろう／いくつといくつ／3つのかず／とけい
const {chromium}=require('playwright');
const path=require('path');
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1280,height:900}});
const errs=[];pg.on('pageerror',e=>errs.push(String(e)));
await pg.route('**/fonts.g*/**',r=>r.abort());
await pg.goto('file://'+path.resolve(__dirname,'..','index.html'));await pg.waitForTimeout(400);
const go=(n,a)=>pg.evaluate(([n,a])=>window.__okashi.ck.go(n,a),[n,a]);
const nums=async()=>(await pg.locator('#feq .n').allInnerTexts()).map(Number);
const solve=async(f,max=24)=>{for(let k=0;k<max;k++){if(await pg.locator('.result').count())return true;
  if(await pg.locator('#nextBtn').count()){await pg.click('#nextBtn');await pg.waitForTimeout(300);continue;}
  await pg.keyboard.type(String(await f()));await pg.waitForTimeout(900);}return !!(await pg.locator('.result').count());};
const st0=await pg.evaluate('window.__okashi.S.stamps.length');
// 1 10を つくろう：メニュー→はやわざ（しきだけ）
await go('s1m');await pg.click('.choice[data-m="fnum"]');await pg.waitForTimeout(300);
console.log('s1 fnum 絵なし:',await pg.locator('.f-visual').count()===0);
console.log('s1 result:',await solve(async()=>{const n=await nums();return 10-n[0];}),'★行:',await pg.locator('.res-num').first().innerText(),'はんこ:',await pg.locator('.res-stamp').count());
// 1 えつき
await go('s1',{m:'fpic'});await pg.waitForTimeout(300);console.log('s1 fpic 絵あり:',await pg.locator('.f-visual').count()===1);
// 2 いくつと いくつ はやわざ えつき
await go('ik');await pg.click('.choice[data-m="fpic"][data-c="to"]');await pg.waitForTimeout(300);
console.log('ik hy pic 絵あり:',await pg.locator('.ik-vis').count()===1,'tag:',await pg.locator('.tag .tg-sub').first().innerText());
console.log('ik result:',await solve(async()=>{const n=await nums();return n[1]-n[0];}),'はんこ:',await pg.locator('.res-stamp').count());
// 3 3つの かず はやわざ
await go('t3menu',0);await pg.click('.choice[data-m="fnum"][data-c="add"]');await pg.waitForTimeout(300);
console.log('t3 result:',await solve(async()=>{const t=(await pg.locator('#feq').innerText()).replace(/\s/g,'');const m=t.match(/^(\d+)([+−\-])(\d+)([+−\-])(\d+)/);const ap=(x,o,y)=>o==='+'?x+y:x-y;return ap(ap(+m[1],m[2],+m[3]),m[4],+m[5]);}),'はんこ:',await pg.locator('.res-stamp').count());
// 4 とけい はやわざ：レッスンなしで はじまる
await pg.evaluate("window.__okashi.S.settings.ckfast=true");await go('ckmenu');await pg.waitForTimeout(300);
console.log('ckSeg はやわざ選択:',await pg.locator('#ckSeg button[data-f="1"][aria-pressed="true"]').count());
await go('ckmenu');await pg.click('[data-ckgo="0"]');await pg.waitForTimeout(500);
const ph=await pg.evaluate("window.__okashi.ck.CKDBG.get().phase");
console.log('とけい はやわざ phase:',ph,'tag:',await pg.locator('.tag .tg-sub').first().innerText());
console.log('はんこ ふえた:',(await pg.evaluate('window.__okashi.S.stamps.length'))-st0,'種類:',JSON.stringify((await pg.evaluate('window.__okashi.S.stamps')).slice(-3).map(x=>x.op)));
await go('home');await pg.waitForTimeout(300);await pg.locator('.stamp-grid').screenshot({path:'shots/hy_stamps.png'});
console.log('ERR',errs);await br.close();})();
