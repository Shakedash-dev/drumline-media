// Static app-look components for carousel slides / stories.
const NM = {repiki: 'Repinique', snare: 'Caixa', dobrada1: 'Dobrada', fundu: 'Fundu'};
function staticGrid(host, opts = {}) {
  const g = document.createElement('div'); g.className = 'sgrid';
  const mute = opts.mute || [];
  for (const i of ['repiki', 'snare', 'dobrada1', 'fundu']) {
    const r = document.createElement('div'); r.className = 'row' + (mute.includes(i) ? ' dim' : '');
    r.innerHTML = `<div class="lab"><div class="ms ${mute.includes(i) ? 'on' : ''}">M</div><span>${NM[i]}</span></div>`;
    const cells = document.createElement('div'); cells.className = 'cells';
    for (let b = 0; b < 4; b++) {
      const bd = document.createElement('div'); bd.className = 'beat';
      for (let s = 0; s < 4; s++) {
        const e = GROOVE.find(e => e.instrumentId === i && e.beat === b && e.subdivisionIndex === s);
        const c = document.createElement('div'); c.className = 'cell' + (s === 0 ? ' bs' : '');
        if (e) {
          c.className = 'cell ' + (e.isRoll ? 'roll' : e.articulationId !== 'default' ? 'alt' : 'on');
          c.style.opacity = .5 + .5 * e.velocity;
          if (e.articulationId !== 'default') c.textContent = e.articulationId.slice(0, 2).toUpperCase();
        }
        if (opts.ph === b * 4 + s) c.classList.add('ph');
        bd.appendChild(c);
      }
      cells.appendChild(bd);
    }
    r.appendChild(cells); g.appendChild(r);
  }
  host.appendChild(g);
}
// Simple flat surdo drawing (green shell, gold band, cream head)
function surdo(w) {
  const rods = [14, 30, 50, 70, 86].map(x => {
    const top = 18 + 12 * Math.sqrt(1 - ((x - 50) / 44) ** 2);
    const bot = 80 + 12 * Math.sqrt(1 - ((x - 50) / 44) ** 2);
    return `<line x1="${x}" y1="${top}" x2="${x}" y2="${bot}" stroke="#e8e4d8" stroke-width="2"/>`;
  }).join('');
  return `<svg width="${w}" height="${w * 1.0}" viewBox="0 0 100 100">
  <defs><linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#1c6e39"/><stop offset=".45" stop-color="#2ea34f"/><stop offset="1" stop-color="#155a2c"/></linearGradient></defs>
  <path d="M6 18 V80 A44 12 0 0 0 94 80 V18" fill="url(#sh)" stroke="#e8e4d8" stroke-width="2.5"/>
  <path d="M6 46 Q50 66 94 46" stroke="#F2C230" stroke-width="8" fill="none"/>
  ${rods}
  <ellipse cx="50" cy="18" rx="44" ry="12" fill="#efe9d8" stroke="#e8e4d8" stroke-width="2.5"/></svg>`;
}
