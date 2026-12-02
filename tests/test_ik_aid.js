// いくつといくつ：こたえの かず の しぼりこみ・ふた・読み上げ
const {chromium}=require('playwright');
const path=require('path');
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1280,height:900}});
const errs=[];pg.on('pageerror',e=>errs.push(String(e)));
await pg.route('**/fonts.g*/**',r=>r.abort());
await pg.addInitScript("window.__said=[];addEventListener('DOMContentLoaded',()=>{speechSynthesis.speak=u=>{window.__said.push(u.text)}})");
await pg.goto('file://'+path.resolve(__dirname,'..','index.html'));await pg.waitForTimeout(400);
await pg.evaluate("window.__okashi.ck.go('ik')");await pg.waitForTimeout(200);
await pg.click('#ikSeg button[data-v="1"]');
await pg.click('.choice[data-k="to"]:not([data-np])');await pg.waitForTimeout(300);
const before=await pg.locator('.ik-b').count(),lid0=await pg.locator('.ik-vis.cover').count();
await pg.waitForTimeout(2100);
console.log('ふた前 かくれ分表示',before,'cover前',lid0,'cover後',await pg.locator('.ik-vis.cover').count());
await pg.screenshot({path:'shots/ik_lid.png'});
const answers=[];
for(let k=0;k<10;k++){
  const n=+(await pg.locator('#feq .n').first().innerText()),t=+(await pg.locator('#feq .n').nth(1).innerText());
  answers.push(t-n);await pg.keyboard.type(String(t-n));await pg.waitForTimeout(1300);
}
console.log('こたえ',answers.join(','),'ぜんぶ1:',answers.every(a=>a===1));
console.log('said',JSON.stringify((await pg.evaluate('window.__said')).slice(0,3)));
console.log('result',await pg.locator('.result').count());
console.log('ERR',errs);await br.close();})();
