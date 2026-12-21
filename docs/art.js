// Line drawings use the text colour of the corresponding stage.
const drawings = {
  primes: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="2"/><path d="M12 1v4m0 14v4M1 12h4m14 0h4"/>',
  fork: '<circle cx="5" cy="12" r="2.5"/><circle cx="19" cy="5" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M7.5 12c5.5 0 3-7 9-7m-9 7c5.5 0 3 7 9 7"/>',
  bound: '<path d="M3 4h18M4 20V9m0 11h16M7 16l4-5 4 2 5-6"/>',
  check: '<path d="M14 3H5v18h14V8l-5-5v5h5M8 14l3 3 5-6"/>',
  blocks: '<ellipse cx="8" cy="12" rx="5" ry="9" transform="rotate(-20 8 12)"/><ellipse cx="16" cy="12" rx="5" ry="9" transform="rotate(20 16 12)"/>',
  curve: '<path d="M2 16c3-18 15-9 10-3S6 4 14 4s10 16 1 16c-7 0-4-7 1-6 4 1 5 4 6 6"/>',
  prime: '<circle cx="10" cy="10" r="7"/><path d="M15 15l6 6M7 10h6m-3-3v6"/>',
  layers: '<path d="M2 7l10-5 10 5-10 5L2 7zm0 5 10 5 10-5m-20 5 10 5 10-5"/>',
  wave: '<path d="M2 12h20M12 2v20M2 17c5 0 7-4 8-14m4 18c1-10 3-14 8-14"/>',
  test: '<circle cx="12" cy="12" r="9"/><path d="M7 12l3 3 7-7"/>',
  lines: '<path d="M2 19L21 5M6 22L16 2M2 12h20M3 5l18 14M7 2l10 20"/>',
  matrix: '<path d="M6 3H3v18h3M18 3h3v18h-3M8 7h1m6 0h1m-8 5h1m6 0h1m-8 5h1m6 0h1"/>',
  polynomial: '<path d="M2 18C6 18 8 7 12 7s6 11 10 11M2 6c4 0 6 11 10 11S18 6 22 6"/>',
  cycle: '<path d="M4 9a8.5 8.5 0 0 1 15-2l2 3m0-6v6h-6M20 15a8.5 8.5 0 0 1-15 2l-2-3m0 6v-6h6"/>',
  shield: '<path d="M12 2l8 3v6c0 5-4 9-8 11-4-2-8-6-8-11V5l8-3Zm-4 9 3 3 5-5"/>',
  group: '<circle cx="12" cy="4" r="2"/><circle cx="4" cy="17" r="2"/><circle cx="20" cy="17" r="2"/><path d="M11 6 5 15m8-9 6 9M6 17h12m-6-9v12m-5-5 10-5M7 10l10 5"/>',
  question: '<circle cx="12" cy="12" r="9"/><path d="M9 9a3 3 0 1 1 4.5 2.6c-1 .4-1.5 1.4-1.5 2.4m0 3v.1"/>',
  graph: '<rect x="9" y="2" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="16" y="16" width="6" height="6" rx="1"/><path d="M12 8v4H5v4m7-4h7v4"/>',
  list: '<path d="M3 5h1m4 0h13M3 12h1m4 0h13M3 19h1m4 0h13"/>',
  next: '<path d="M4 12h16m-7-7 7 7-7 7"/>',
  prev: '<path d="M20 12H4m7-7-7 7 7 7"/>',
  external: '<path d="M6 18 18 6M7 6h11v11"/>'
};

function icon(name) {
  return `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">${drawings[name]}</svg>`;
}

// Two families of ellipses, engraved in the colours of the two root blocks.
function engraving() {
  const family = (x, angle, color) => Array.from({length: 31}, (_, i) =>
    `<ellipse rx="${77 - i * 0.82}" ry="${19 + i * 1.04}" transform="translate(${x} 64) rotate(${angle * (18 + i * 1.82)})" stroke="${color}"/>`
  ).join("");
  return `<svg viewBox="0 0 316 128" fill="none" stroke-width=".67">
    ${family(116, -1, "#167668")}${family(200, 1, "#b3582b")}
    <path d="M10 64H306" stroke="#647d75" stroke-dasharray="2 4"/>
    <circle cx="116" cy="64" r="3.5" fill="#126456"/><circle cx="200" cy="64" r="3.5" fill="#af522d"/>
  </svg>`;
}

function diagram(name) {
  if (name === "blocks") {
    return `<div class="display blocks"><span>257</span> + <span>257</span> = 514</div>`;
  }
  const primes = [2, 3, 5, 7, 11, 13, 17];
  return `<div class="number-line" role="img" aria-label="Among the primes, only 2 may ramify">
    ${primes.map(p => `<span>${p}</span>`).join("")}<span>…</span></div>`;
}

// A dot for every root. A cycle is laid out as a spiral to keep all 257 dots
// individually visible. Both fixed points lie outside the 255-cycle.
function orbitDrawing(cycles) {
  function spiral(n, x, color, label) {
    const points = [];
    for (let i = 0; i < n; i++) {
      const t = Math.sqrt(i + 1) * 3.5;
      const r = t * 1.89;
      points.push(`<circle cx="${(x + r * Math.cos(t)).toFixed(2)}" cy="${(122 + r * Math.sin(t)).toFixed(2)}" r="4.4"/>`);
    }
    return `<g fill="${color}">${points.join("")}<text x="${x}" y="268" text-anchor="middle" font-size="24">${label}</text></g>`;
  }
  return spiral(257, 132, "#126456", cycles ? "√2 ↦ 23" : "257 roots of f")
    + spiral(cycles ? 255 : 257, 428, "#a94b25", cycles ? "√2 ↦ 8" : "257 conjugates")
    + (cycles ? '<g fill="#213e68"><circle cx="310" cy="110" r="6"/><circle cx="310" cy="134" r="6"/></g>' : "");
}
