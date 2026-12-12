// node render_overlay.js overlay.html timeline.json base_video.mp4 audio.wav out.mp4 [fps]
// Renders a transparent HTML overlay frame by frame (window.renderFrame(t)) and composites it over a filmed video.
const {chromium} = require('playwright'); const {spawn} = require('child_process'); const fs = require('fs'); const path = require('path');
(async () => {
  const [html, tlPath, video, wav, out, fpsArg] = process.argv.slice(2); const fps = +(fpsArg || 30);
  const TL = JSON.parse(fs.readFileSync(tlPath)); const dur = TL.duration;
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1080, height: 1920}, deviceScaleFactor: 1});
  await p.addInitScript(`window.TL=${JSON.stringify(TL)}`);
  await p.goto('file://' + path.resolve(html)); await p.evaluate(() => document.fonts.ready);
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-i', video, '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', '-', '-i', wav,
    '-filter_complex', `[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=${fps},setsar=1[bg];[bg][1:v]overlay=0:0:shortest=1,format=yuv420p[v]`,
    '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'slow', '-crf', '18', '-r', String(fps), '-g', String(fps),
    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', String(dur), '-movflags', '+faststart', out], {stdio: ['pipe', 'inherit', 'inherit']});
  const n = Math.ceil(dur * fps);
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => window.renderFrame(t), i / fps);
    const buf = await p.screenshot({type: 'png', omitBackground: true});
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('wrote', out, n, 'frames');
})();
