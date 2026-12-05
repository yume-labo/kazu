// いくつといくつ：こたえの かず の しぼりこみ・→で ふえる おかし・読み上げ
const {chromium}=require('playwright');
const path=require('path');
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1280,height:900}});
const errs=[];pg.on('pageerror',e=>errs.push(String(e)));
await pg.route('**/fonts.g*/**',r=>r.abort());
await pg.addInitScript("window.__said=[];addEventListener('DOMContentLoaded',()=>{speechSynthesis.speak=u=>{window.__said.push(u.text)}})");
await pg.goto('file://'+path.resolve(__dirname,'..','index.html'));await pg.waitForTimeout(400);
const go=(n,a)=>pg.evaluate(([n,a])=>window.__okashi.ck.go(n,a),[n,a]);
const nums=async()=>(await pg.locator('#feq .n').allInnerTexts()).map(Number);
// ぜんぶ の はんいで：→ を おして ふえた かず＝こたえ、さいだいで とまる、← で へる
await go('ik');await pg.click('#ikSeg button[data-v="0"]');
await pg.click('.choice[data-m="pic"][data-c="to"]');await pg.waitForTimeout(300);
const [a,n]=await nums();
const start=await pg.locator('#ikRow .ik-c').count();
for(let k=0;k<12;k++){await pg.keyboard.press('ArrowRight');await pg.waitForTimeout(40);}
const added=await pg.locator('#ikRow .ik-add').count(),nums1=await pg.locator('#ikRow .ik-num').allInnerTexts();
await pg.screenshot({path:'shots/ik_plus.png'});
await pg.keyboard.press('ArrowLeft');await pg.waitForTimeout(40);
const afterLeft=await pg.locator('#ikRow .ik-add').count();
await pg.click('#ikPlus');await pg.waitForTimeout(40);
console.log(`a=${a} n=${n} はじめ=${start} →で ふえた=${added}（こたえ ${n-a}）ばんごう=${nums1.join(',')} ←のあと=${afterLeft} ボタンのあと=${await pg.locator('#ikRow .ik-add').count()}`);
console.log('ok:',start===a&&added===n-a&&afterLeft===n-a-1);
// こたえて つぎへ。→ を つかったら はやわざ★ には ならない
await pg.keyboard.type(String(n-a));await pg.waitForTimeout(400);
console.log('fb:',await pg.locator('#fb').innerText());
// こたえの かず「1だけ」：10もん ぜんぶ 1
await go('ik');await pg.click('#ikSeg button[data-v="1"]');
await pg.click('.choice[data-m="pic"][data-c="to"]');await pg.waitForTimeout(300);
const answers=[];
for(let k=0;k<10;k++){const [x,t]=await nums();answers.push(t-x);await pg.keyboard.type(String(t-x));await pg.waitForTimeout(1300);}
console.log('こたえ',answers.join(','),'ぜんぶ1:',answers.every(v=>v===1));
console.log('said',JSON.stringify((await pg.evaluate('window.__said')).slice(0,4)));
console.log('result',await pg.locator('.result').count());
console.log('ERR',errs);await br.close();})();
