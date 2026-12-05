const {chromium}=require('playwright');
(async()=>{
const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1280,height:900}});
const errs=[];pg.on('pageerror',e=>errs.push(String(e)));pg.on('console',m=>m.type()==='error'&&errs.push(m.text()));
await pg.route('**/fonts.g*/**',r=>r.abort());
await pg.goto('file://'+require('path').resolve(__dirname,'..','index.html'));await pg.waitForTimeout(500);
// 図鑑コンプリート状態に
await pg.evaluate(()=>{const o=window.__okashi;o.S.shop.unlocked=12;o.S.shop.specials=['goldmac','rainbow','crown'];});
await pg.evaluate("window.__okashi.ck.go('home')");await pg.waitForTimeout(1500);
console.log('overlay',await pg.locator('.kb-card h2').innerText());
await pg.click('#kbN');await pg.waitForTimeout(1800);
console.log('step2',await pg.locator('.kb-card h2').innerText());
await pg.click('.kb-sw[data-id=macaron]');await pg.click('.kb-sw[data-id=candy]');await pg.click('#kbN');await pg.waitForTimeout(300);
console.log('step3',(await pg.locator('.kb-card h2').innerText()));
await pg.click('#kbN');await pg.waitForTimeout(300);
await pg.click('.kb-it[data-id=egg]');await pg.click('.kb-it[data-id=whisk]');await pg.click('#kbN');await pg.waitForTimeout(300);
console.log('step5',(await pg.locator('.kb-card h2').innerText()));
await pg.screenshot({path:'shots/k1.png'});
await pg.click('#kbN');await pg.waitForTimeout(500);
console.log('kobo state',JSON.stringify(await pg.evaluate("window.__okashi.S.kobo")),await pg.evaluate("document.body.className"));
await pg.screenshot({path:'shots/k2.png'});
// 材料を足して作る
await pg.evaluate(()=>{const o=window.__okashi;['egg','sugar','sugar','nuts','nuts','bowl','pipe','oven'].forEach(o.giveItem);});
await pg.evaluate("window.__okashi.ck.go('kobo','now')");await pg.waitForTimeout(300);
console.log('canMake macaron',await pg.evaluate("window.__okashi.canMake('macaron')"));
await pg.click('[data-make=macaron]');await pg.waitForTimeout(400);await pg.screenshot({path:'shots/k3.png'});
await pg.click('#mkOk');await pg.waitForTimeout(300);
console.log('after make',JSON.stringify(await pg.evaluate("[window.__okashi.S.kobo.targets,window.__okashi.S.kobo.made,window.__okashi.S.kobo.inv]")));
for(const t of ['recipe','ing','tool']){await pg.evaluate(`window.__okashi.ck.go('kobo','${t}')`);await pg.waitForTimeout(200);}
await pg.screenshot({path:'shots/k4.png'});
// 結果画面でもらう
await pg.evaluate("window.__okashi.ck.go('gresult',{op:'+',box:true})");await pg.waitForTimeout(600);
console.log('kgain',await pg.locator('.kgain').count());
await pg.evaluate("window.__okashi.ck.go('home')");await pg.waitForTimeout(500);await pg.screenshot({path:'shots/k5.png',fullPage:true});
console.log('ERR',errs);await br.close();})();
