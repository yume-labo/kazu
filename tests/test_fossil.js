const {chromium}=require('playwright');
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1280,height:900},deviceScaleFactor:1});
const errs=[];pg.on('pageerror',e=>errs.push(String(e)));
await pg.route('**/fonts.g*/**',r=>r.abort());
await pg.goto('file://'+require('path').resolve(__dirname,'..','index.html'));await pg.waitForTimeout(400);
await pg.evaluate(()=>{const o=window.__okashi;o.S.shop.unlocked=12;o.S.shop.specials=['goldmac','rainbow','crown'];o.S.kobo={opened:true,targets:['candy'],made:{},inv:{},tools:[],seen:{},tt:{},fossil:{done:[],got:[],ctr:0}};});
// 結果画面を 8回（=4まい）
for(let i=0;i<8;i++){await pg.evaluate("window.__okashi.ck.go('gresult',{op:'+',box:true})");await pg.waitForTimeout(150);}
console.log('fossil',JSON.stringify(await pg.evaluate("window.__okashi.S.kobo.fossil")));
await pg.evaluate("window.__okashi.ck.go('kobo','fossil')");await pg.waitForTimeout(300);
await pg.screenshot({path:'shots/f1.png'});
// タップで はめる：トレイの ピース→対応スロット
for(let i=0;i<4;i++){
  await pg.click(`#fzTray .fz-pc[data-i="${i}"]`);
  // まちがいも ためす
  if(i===0){const wrong=await pg.locator('.fz-slot[data-i="1"]');await wrong.click();}
  await pg.click(`.fz-slot[data-i="${i}"]`);await pg.waitForTimeout(150);
}
await pg.screenshot({path:'shots/f2.png'});
await pg.waitForTimeout(2500);
await pg.screenshot({path:'shots/f3.png'});
console.log('after',JSON.stringify(await pg.evaluate("window.__okashi.S.kobo.fossil")));
await pg.click('#fzNext');await pg.waitForTimeout(300);await pg.screenshot({path:'shots/f4.png'});
console.log('ERR',errs);await br.close();})();
