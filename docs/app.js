"use strict";

const $ = selector => document.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const byId = new Map(steps.map((step, index) => [step.id, { ...step, index }]));
const number = n => String(n + 1).padStart(2, "0");
const titles = {context: "Context", search: "Search", proof: "Proof", open: "Open question"};
const plot = $(".plot");
const reader = $("#reader");
const compact = matchMedia("(max-width: 920px)");
let current = byId.get(steps[0].id);
let view = "graph";
let highlight = "";

function drawBoard() {
  $(".nodes").innerHTML = steps.map((s, i) => `
    <a id="node-${s.id}" class="node ${s.type}" href="#map/${s.id}"
       aria-controls="reader"
       style="--col:${s.pos[0]+1};--row:${s.pos[1]+1}">
      <span class="ordinal">${number(i)}</span>${icon(s.icon)}
      <span class="node-copy"><strong>${s.label}</strong><small>${s.credit}</small></span>
    </a>`).join("");
  for (const a of all(".node")) {
    a.addEventListener("click", () => {
      if (current.id === a.id.slice(5)) focusReader();
    });
    a.addEventListener("keydown", moveFocus);
  }
}

function moveFocus(event) {
  const dir = {ArrowDown:[0,1], ArrowUp:[0,-1], ArrowRight:[1,0], ArrowLeft:[-1,0]}[event.key];
  if (!dir) return;
  const s = byId.get(event.currentTarget.id.slice(5));
  const next = view === "list" ? steps[s.index + dir[1] + dir[0]]
    : steps.find(t => t.pos[0] === s.pos[0] + dir[0] && t.pos[1] === s.pos[1] + dir[1]);
  if (!next) return;
  event.preventDefault();
  $("#node-" + next.id).focus();
}

// Route between the actual card boundaries, including after font or size changes.
function drawEdges() {
  if (view !== "graph" || $("#page-map").hidden) return;
  const region = plot.getBoundingClientRect();
  const boxes = {};
  for (const s of steps) {
    const b = $("#node-" + s.id).getBoundingClientRect();
    const l = b.left - region.left, t = b.top - region.top;
    boxes[s.id] = {l, t, r:l+b.width, b:t+b.height, x:l+b.width/2, y:t+b.height/2, w:b.width};
  }
  const paths = edges.map(([from, to, side]) => {
    const a = boxes[from], b = boxes[to];
    const active = current.id === from || current.id === to;
    const ink = active ? "selected" : "normal";
    const sign = Math.sign(b.x - a.x);
    let d;
    if (side) {
      const left = side === "left";
      const x = left ? a.l : a.r;
      const out = left ? -1 : 1;
      const w = Math.min(21, Math.floor((left ? a.l : region.width - a.r) * .7));
      d = `M${x} ${a.y} q${out*w} 0 ${out*w} ${w} V${b.y-w} q0 ${w} ${-out*(w-2)} ${w}`;
    } else if (Math.abs(a.y - b.y) < 1) {
      d = `M${a.x+sign*a.w/2} ${a.y} H${b.x-sign*(b.w/2+2)}`;
    } else if (Math.abs(a.x - b.x) < 1) {
      d = `M${a.x} ${a.b} V${b.t-2}`;
    } else {
      const y = (a.b + b.t)/2;
      const x1 = a.x + sign * a.w * .23;
      const x2 = b.x - sign * b.w * .31;
      const r = Math.min(9, (b.t - a.b)/3);
      d = `M${x1} ${a.b} V${y-r} q0 ${r} ${sign*r} ${r} H${x2-sign*r} q${sign*r} 0 ${sign*r} ${r} V${b.t-2}`;
    }
    return `<path d="${d}" class="${ink} ${side ? "influence" : ""}" marker-end="url(#arrow-${ink})"/>`;
  });
  $(".paths").innerHTML = `<defs>${["normal","selected"].map(k =>
    `<marker id="arrow-${k}" class="${k}" viewBox="0 0 8 8" refX="7" refY="4"
      markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" orient="auto">
      <path d="M0 0L8 4L0 8L2 4Z"/></marker>`).join("")}</defs>${paths.join("")}`;
}

function chooseView(mode) {
  view = mode;
  $(".board").classList.toggle("listed", view === "list");
  for (const b of all("[data-view]")) b.setAttribute("aria-pressed", b.dataset.view === mode);
  drawEdges();
  if (view === "list") revealNode();
}

function revealNode() {
  const a = $("#node-" + current.id);
  if (view === "list" && (a.offsetTop < plot.scrollTop || a.offsetTop + a.offsetHeight > plot.scrollTop + plot.clientHeight)) {
    plot.scrollTop = a.offsetTop - 8;
  }
}

function focusReader() {
  if (compact.matches) {
    reader.focus({preventScroll:true});
    reader.scrollIntoView({block:"start"});
  }
}

function stepURL(s, term = "") {
  const query = term ? "?" + new URLSearchParams({find:term}) : "";
  return `#map/${s.id}${query}`;
}

function stepLink(s, term) {
  return `<a href="${stepURL(s, term)}"><span>${number(s.index)}</span> ${s.label}</a>`;
}

function sourceLink(id) {
  const [author, title, , url] = sources[id];
  return `<a class="citation" href="${url}" target="_blank" rel="noreferrer">
    <span><strong>${author}</strong><cite>${title}</cite></span>${icon("external")}</a>`;
}

function showDetail(s) {
  current = s;
  for (const a of all(".node")) {
    if (a.id === "node-" + s.id) a.setAttribute("aria-current","step");
    else a.removeAttribute("aria-current");
  }
  $(".counter").innerHTML = `<span class="stage ${s.type}">${titles[s.type]}</span> ${number(s.index)} / ${steps.length}`;
  $("#prev").disabled = s.index === 0;
  $("#next").disabled = s.index === steps.length-1;
  const links = edges.filter(([,to]) => to === s.id).map(([from]) => stepLink(byId.get(from), highlight));
  const follows = edges.filter(([from]) => from === s.id).map(([,to]) => stepLink(byId.get(to), highlight));
  $("#detail").innerHTML = `
    <h2>${s.title}</h2>
    <p class="lead">${s.lead}</p>
    ${s.art ? diagram(s.art) : `<div class="display">${s.formula}</div>`}
    <h3>${s.heading}</h3>
    <p>${s.story}</p>
    <details><summary>Mathematical details</summary><p>${s.more}</p></details>
    ${s.refs.length ? `<h3>Sources</h3>${s.refs.map(id => `<div class="role">${sourceLink(id)}<p>${sources[id][2]}</p></div>`).join("")}` : ""}
    ${links.length ? `<h3>Builds on</h3><div class="connections">${links.join("")}</div>` : ""}
    ${follows.length ? `<h3>Leads to</h3><div class="connections">${follows.join("")}</div>` : ""}
    <div class="reader-foot"><span>Paper &sect;${s.section}</span><a href="#result">The result →</a></div>`;
  reader.scrollTop = 0;
  $("#detail").scrollTop = 0;
  revealNode();
  drawEdges();
}

const normalize = text => text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
const index = Object.entries(sources).map(([id, [author, title, note]]) => {
  const related = [...byId.values()].filter(s => s.refs.includes(id));
  const terms = [author, title, note, ...related.flatMap(s => [s.label,s.title])];
  return {id, note, related, text:normalize(terms.join(" "))};
});

function searchSources(term) {
  const words = normalize(term).trim().split(/\s+/);
  const found = index.filter(s => words.every(q => s.text.includes(q)));
  const matches = new Set(found.flatMap(s => s.related.map(step => step.id)));
  return {found, matches};
}

function showIndex() {
  const term = $("#filter").value.trim();
  const {found, matches} = searchSources(term);
  $("#count").textContent = `${found.length} of ${index.length} works`;
  $("#trace").hidden = !term || !matches.size;
  $("#trace").href = "#map?" + new URLSearchParams({find:term});
  $("#trace").textContent = `Show ${matches.size} ${matches.size === 1 ? "step" : "steps"} on map →`;
  $("#bibliography").innerHTML = found.map(({id,note,related}) => `
    <article class="work">
      ${sourceLink(id)}
      <p>${note}</p>
      <div class="connections">${related.map(s => stepLink(s,term)).join("")}</div>
    </article>`).join("") || "<p>No matches. Try a surname or a shorter phrase.</p>";
}

function markMatches(term) {
  const {matches} = searchSources(term);
  highlight = matches.size ? term : "";
  $(".highlights").hidden = !highlight;
  $("#match-label").textContent = `${matches.size} ${matches.size === 1 ? "step" : "steps"} linked to “${term}”`;
  for (const s of steps) {
    const node = $("#node-" + s.id);
    node.classList.toggle("match", Boolean(highlight) && matches.has(s.id));
    node.href = stepURL(s, highlight);
    if (highlight && matches.has(s.id)) node.setAttribute("aria-describedby","match-label");
    else node.removeAttribute("aria-describedby");
  }
  return highlight && steps.find(s => matches.has(s.id));
}

function showOrbits(mode) {
  for (const b of all("[data-mode]")) b.setAttribute("aria-pressed", b.dataset.mode === mode);
  const cycles = mode === "cycles";
  $("#orbits").innerHTML = orbitDrawing(cycles);
  $("#orbit-label").textContent = cycles
    ? "At 31 the green block is a single 257-cycle. The other block splits into an orange 255-cycle and two fixed points in blue. The labels show the two reductions of √2."
    : "Each dot represents one root. The two colours distinguish the factors exchanged by √2 ↦ −√2. Switch to the reduction at 31 to see their different cycle patterns.";
}

function route(initial = false) {
  const [path, query] = location.hash.slice(1).split("?");
  const [name, id] = path.split("/");
  const page = ["sources", "result"].includes(name) ? name : "map";
  const changedPage = $("#page-" + page).hidden;
  for (const nav of all("[data-page]")) {
    const selected = nav.dataset.page === page;
    $("#page-" + nav.dataset.page).hidden = !selected;
    if (selected) nav.setAttribute("aria-current", "page");
    else nav.removeAttribute("aria-current");
  }
  if (page === "map") {
    const term = (new URLSearchParams(query).get("find") || "").slice(0,100);
    if (term) {
      $("#filter").value = term;
      showIndex();
    }
    const firstMatch = markMatches(term);
    showDetail(byId.get(id) || byId.get(firstMatch?.id) || current);
    if (id) focusReader();
  }
  const title = page === "map" ? current.label : page === "result" ? "The result" : "Sources";
  document.title = title + " · Ramified at 2";
  if (!id || !compact.matches && (initial || changedPage || reader.getBoundingClientRect().top < 0)) {
    window.scrollTo(0,0);
  }
}

for (const el of all(".engraving")) el.innerHTML = engraving();
for (const b of all("[data-view]")) {
  b.insertAdjacentHTML("afterbegin", icon(b.dataset.view));
  b.addEventListener("click", () => chooseView(b.dataset.view));
}
for (const b of all("[data-mode]")) b.addEventListener("click", () => showOrbits(b.dataset.mode));
for (const [id,offset] of [["prev",-1],["next",1]]) {
  const button = $("#" + id);
  button.innerHTML = icon(id);
  button.addEventListener("click", () => {
    location.hash = stepURL(steps[current.index + offset], highlight);
  });
}
$(".return").addEventListener("click", () => {
  $("#node-" + current.id).focus({preventScroll:true});
  $(".board").scrollIntoView({block:"start"});
});
$("#filter").addEventListener("input", showIndex);
$("#filter").addEventListener("keydown", event => {
  if (event.key === "Enter" && !$("#trace").hidden) $("#trace").click();
});
window.addEventListener("hashchange", () => route());
drawBoard();
showIndex();
showOrbits("blocks");
route(true);
new ResizeObserver(drawEdges).observe(plot);
document.fonts.ready.then(drawEdges);
