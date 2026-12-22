// [LUFS=-14 | AF=anull] node render_video.js page.html timeline.json audio.wav out.mp4 [fps]
const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');const path=require('path');
(async()=>{
  const [html,tlPath,wav,out,fpsArg]=process.argv.slice(2);const fps=+(fpsArg||30);
  const TL=JSON.parse(fs.readFileSync(tlPath));const dur=TL.duration;
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  await p.addInitScript(`window.TL=${JSON.stringify(TL)}`);
  await p.goto('file://'+path.resolve(html));await p.evaluate(()=>document.fonts.ready);
  const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',String(fps),'-i','-','-i',wav,
    '-c:v','libx264','-profile:v','high','-preset','slow','-crf','17','-pix_fmt','yuv420p','-r',String(fps),'-g',String(fps),
    '-af',process.env.AF||'acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I='+(process.env.LUFS||-14)+':TP=-1.5:LRA=11','-c:a','aac','-b:a','192k','-ar','48000',
    '-shortest','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
  const n=Math.ceil(dur*fps);
  for(let i=0;i<n;i++){await p.evaluate(t=>window.renderFrame(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:92});
    if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('wrote',out,n,'frames');
})();
