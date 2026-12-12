// Deterministic reel renderer: window.renderFrame(t) paints the stage for time t (s).
// Needs window.TL (timeline from render_audio.py) and window.REEL (scene config).
const NAMES={repiki:'Repinique',repiki2:'Repinique 2',snare:'Caixa',dobrada1:'Dobrada',dobrada2:'Dobrada 2',fundu:'Fundu',tamborim:'Tamborim',agogo1:'Agogô',agogo4:'Agogô 4',timbao:'Timbau',pandeiro:'Pandeiro',shaker:'Shaker'};
const ORDER=['repiki','repiki2','snare','tamborim','agogo1','agogo4','pandeiro','shaker','timbao','dobrada2','dobrada1','fundu'];
const TAG=a=>{const w=a.replace(/_/g,' ').split(' ');return (w.length>1?w[0][0]+w[w.length-1][0]:a.slice(0,2)).toUpperCase()};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=x=>1-Math.pow(1-clamp(x),3);
function el(tag,cls,html){const e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e}
let rows={},gridEl,curKey='';
function insts(){return (REEL.order||ORDER).filter(i=>TL.instruments.includes(i))}
function buildGrid(host){
  gridEl=el('div','grid');host.appendChild(gridEl);
  for(const i of insts()){
    const r=el('div','row');const lab=el('div','lab');
    const m=el('div','ms','M');lab.appendChild(m);let so=null;if(REEL.showSolo){so=el('div','ms','S');lab.appendChild(so)}
    lab.appendChild(el('span','',(REEL.names||{})[i]||NAMES[i]));
    const cells=el('div','cells');r.appendChild(lab);r.appendChild(cells);gridEl.appendChild(r);
    r.dataset.inst=i;rows[i]={r,m,so,cells};
  }
}
function markerAt(t){let m=TL.markers[0];for(const x of TL.markers){if(x.t<=t+1e-6)m=x}return m}
function barOf(m,t){const num=4;const barDur=(m.bd||TL.beat)*num;const b=Math.floor((t-m.t)/barDur);return {b:Math.max(0,b),t0:m.t+Math.max(0,b)*barDur,barDur}}
function paintPlace(t,m){ // "writing" mode: notes appear as they are tapped in
  const key='place:'+m.t;
  if(key!==curKey){curKey=key;const subs=[4,4,4,4];m.events.forEach(h=>{subs[h.beat]=Math.max(subs[h.beat],h.subs)});
    for(const i of insts()){const c=rows[i].cells;c.innerHTML='';rows[i].map={};rows[i].r.classList.remove('dim');rows[i].m.classList.remove('on');
      for(let be=0;be<4;be++){const bd=el('div','beat');c.appendChild(bd);
        for(let s=0;s<subs[be];s++){const ce=el('div','cell'+(s===0?' bs':''));bd.appendChild(ce);rows[i].map[be+':'+s]=ce}}
      rows[i].subs=subs}}
  let last=null;
  for(const h of m.events){const ce=rows[h.inst]&&rows[h.inst].map[h.beat+':'+h.sub];if(!ce)continue;
    const on=t>=h.tp;const base='cell'+(h.sub===0?' bs':'');
    ce.className=on?('cell '+(h.roll?'roll':h.art!=='default'?'alt':'on')):base;ce.style.opacity=on?0.5+0.5*h.vel:'';ce.textContent=on&&h.art!=='default'?TAG(h.art):'';
    ce.style.transform='';ce.style.boxShadow='';
    if(on){const dt=t-h.tp;if(dt<0.22){const k=1-dt/0.22;ce.style.transform=`scale(${1+0.3*k})`;ce.style.boxShadow=`0 0 ${40*k}px ${10*k}px rgba(232,201,123,${0.6*k})`}last={h,ce}}}
  const tap=document.getElementById('tapdot');
  if(tap){if(last&&t-last.h.tp<0.2){const r=last.ce.getBoundingClientRect();const k=(t-last.h.tp)/0.2;tap.style.display='';tap.style.left=(r.left+r.width/2-45)+'px';tap.style.top=(r.top+r.height/2-45)+'px';tap.style.opacity=1-k;tap.style.transform=`scale(${0.5+0.8*k})`}else tap.style.display='none'}
  return m;
}
function paintGrid(t){
  const m=markerAt(t);
  if(m.type==='place')return paintPlace(t,m);
  {const tap=document.getElementById('tapdot');if(tap)tap.style.display='none'}const {b,t0,barDur}=barOf(m,t);const key=m.t+':'+b;
  const hits=TL.hits.filter(h=>h.inst!=='whistle'&&!h.grace&&!h.roll&&h.t>=t0-0.002&&h.t<t0+barDur-0.002);
  if(key!==curKey){curKey=key;
    const subs=[4,4,4,4];hits.forEach(h=>{subs[h.beat]=Math.max(subs[h.beat]||4,h.subs)});
    for(const i of insts()){const c=rows[i].cells;c.innerHTML='';rows[i].map={};
      for(let be=0;be<4;be++){const bd=el('div','beat');c.appendChild(bd);
        for(let s=0;s<subs[be];s++){const ce=el('div','cell'+(s===0?' bs':''));bd.appendChild(ce);rows[i].map[be+':'+s]=ce}}
      rows[i].subs=subs;}
    for(const h of hits){const ce=rows[h.inst]&&rows[h.inst].map[h.beat+':'+h.sub];if(!ce)continue;
      ce.className='cell '+(h.art!=='default'?'alt':'on')+(TL.hits.some(x=>x.roll&&Math.abs(x.t-h.t)<(m.bd||TL.beat)/4&&x.inst===h.inst)?' roll':'');
      ce.style.opacity=0.5+0.5*h.vel; if(h.art!=='default') ce.textContent=TAG(h.art);}
  }
  // playhead + flashes
  const BD=m.bd||TL.beat;const pos=(t-t0)/BD;const be=Math.floor(pos);
  for(const i of insts()){const R=rows[i];const n=(R.subs||[4,4,4,4])[clamp(be,0,3)];const s=Math.floor((pos-be)*n);
    for(const k in R.map){const ce=R.map[k];ce.classList.toggle('ph',k===be+':'+s&&t>=TL.markers[0].t);ce.style.transform='';ce.style.boxShadow=''}
    const act=x=>t>=x.from&&t<(x.to||1e9);
    const soloOn=(REEL.solos||[]).filter(act);const soloed=soloOn.some(x=>x.inst===i);
    const muted=(REEL.mutes||[]).some(x=>x.inst===i&&act(x))||(soloOn.length>0&&!soloed);
    R.r.classList.toggle('dim',muted);R.m.classList.toggle('on',(REEL.mutes||[]).some(x=>x.inst===i&&act(x)));if(R.so)R.so.classList.toggle('on',soloed);
    if(muted)continue;
    for(const h of hits){if(h.inst!==i)continue;const dt=t-h.t;if(dt>=0&&dt<0.18){const ce=R.map[h.beat+':'+h.sub];if(!ce)continue;const k=1-dt/0.18;
      ce.style.transform=`scale(${1+0.12*k})`;ce.style.boxShadow=`0 0 ${30*k}px ${8*k}px rgba(232,201,123,${0.55*k})`}}
  }
  return m;
}
function cue(t,c){ // returns style for cue element
  const fi=c.in??0.25, fo=c.out??0.2;
  const a=fi<=0.001?1:ease((t-c.from)/fi), z=c.to? ease((c.to-t)/fo):1; const v=Math.min(a,z);
  const y=(1-a)*(c.dy??40);
  return {o:v, tr:`translate(0,${y}px) scale(${c.pop? (0.92+0.08*a):1})`};
}
function init(){
  const st=document.getElementById('stage');
  buildGrid(document.getElementById('gridHost'));
  for(const c of REEL.cues){c.e=el('div','cue '+(c.cls||''),c.html);c.e.style.cssText=c.css||'';(document.getElementById(c.host||'stage')).appendChild(c.e)}
}
window.renderFrame=function(t){
  if(!gridEl)init();
  const m=paintGrid(t);
  for(const c of REEL.cues){const vis=t>=c.from&&(!c.to||t<c.to);c.e.style.display=vis?'':'none';if(vis){const s=cue(t,c);c.e.style.opacity=s.o;c.e.style.transform=s.tr}}
  // section chip
  const chip=document.getElementById('sect');if(chip){let txt='Groove',cls='chip line';
    if(m.type==='calling'||m.type==='countin'){txt='Next: '+m.name;cls='chip line next'} if(m.type==='break'){txt=m.name;cls='chip gold'}
    if(REEL.chipName)txt=REEL.chipName(m,txt); chip.className=cls;chip.textContent=txt}
  const bpm=document.getElementById('bpm');if(bpm)bpm.textContent=Math.round(60/(m.bd||TL.beat))+' BPM';
  // whistle count-in big numbers
  const ci=document.getElementById('countin');if(ci){const w=TL.hits.filter(h=>h.whistle&&t>=h.t&&t<h.t+(h.bd||TL.beat)*0.95).pop();
    if(w&&(typeof REEL.countin==='function'?REEL.countin(t):REEL.countin!==false)){const k=(t-w.t)/((w.bd||TL.beat)*0.95);ci.style.display='';ci.textContent=w.whistle;ci.style.opacity=1-k*k;ci.style.transform=`translate(-50%,-50%) scale(${1.25-0.25*ease(k*3)})`}else ci.style.display='none'}
  if(REEL.onFrame)REEL.onFrame(t,m);
};
