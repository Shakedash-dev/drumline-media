// node shoot.js page.html out.jpg width height [t]  — still render (JPEG)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const [html,out,w,h,t,tl]=process.argv.slice(2);const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:1});
  if(tl)await p.addInitScript(`window.TL=${fs.readFileSync(tl)}`);
  await p.goto('file://'+path.resolve(html));await p.evaluate(()=>document.fonts.ready);
  if(t!==undefined&&t!=='-')await p.evaluate(t=>window.renderFrame(+t),t);
  await p.screenshot({path:out,type:'jpeg',quality:93});await b.close();console.log('wrote',out)})();
