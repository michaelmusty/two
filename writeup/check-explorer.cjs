// Run with Node.js. This checks the static site, not the mathematical proofs.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const dir = path.resolve(__dirname, "../docs");
const read = file => fs.readFileSync(path.join(dir, file), "utf8");
const { steps, sources, edges, drawings, orbitDrawing } = vm.runInNewContext(
  read("research.js") + "\n" + read("art.js") +
  "\n;({ steps, sources, edges, drawings, orbitDrawing })"
);

const positions = new Set();
const order = new Map(steps.map((s, i) => [s.id, i]));
const cited = new Set();
assert.equal(order.size, steps.length, "Duplicate step ID");
for (const step of steps) {
  const [x,y] = step.pos;
  assert(x >= 0 && x < 3 && y >= 0 && y < 6, step.id);
  assert(!positions.has(String(step.pos)), "Overlapping cards at " + step.pos);
  positions.add(String(step.pos));
  assert(drawings[step.icon], "Missing drawing for " + step.id);
  for (const id of step.refs) {
    assert(Object.hasOwn(sources, id), "Missing source " + id);
    cited.add(id);
  }
}
assert.deepEqual([...cited].sort(), Object.keys(sources).sort(), "Unlinked sources");
for (const [author, title, note, url] of Object.values(sources)) {
  assert(author && title && note && new URL(url).protocol === "https:", title);
}

for (const [a, b] of edges) {
  assert(order.get(a) < order.get(b), `Invalid edge or cycle from ${a} to ${b}`);
}
for (const step of steps.slice(1)) {
  assert(edges.some(([,b]) => b === step.id), "Unreachable step " + step.id);
}
for (const step of steps.slice(0,-1)) {
  assert(edges.some(([a]) => a === step.id), "Dead end at " + step.id);
}

const html = read("index.html");
for (const [,id] of html.matchAll(/href="#map\/([^"]+)"/g)) {
  assert(order.has(id), "Unknown deep link " + id);
}
// Check the connections between the revision notes, map and manuscript.
const notes = fs.readFileSync(path.join(__dirname, "reduction.md"), "utf8");
const manuscript = fs.readFileSync(path.join(__dirname, "explicit-field/discovery.md"), "utf8");
const sections = new Map();
for (const [,title,number] of manuscript.matchAll(/^### ((\d+\.\d+)\. .+)$/gm)) {
  sections.set(number, title.toLowerCase().replace(/[.?]/g, "").replaceAll(" ", "-"));
}
const links = notes.split("\n").filter(row => row.startsWith("| [§"));
assert(links.length, "Missing paper and map references in the reduction notes");
for (const row of links) {
  const paper = row.match(/\[§([\d.]+)\]\(explicit-field\/discovery\.md#([^)]+)\)/);
  const map = row.match(/https:\/\/michaelmusty\.github\.io\/two\/#map\/([^)]+)/);
  assert(paper && map && order.has(map[1]), "Missing section or map step in " + row);
  assert.equal(sections.get(paper[1]), paper[2], "Stale manuscript heading for " + map[1]);
  assert(steps[order.get(map[1])].section.split(", ").includes(paper[1]),
    "The map and revision notes cite different sections for " + map[1]);
}
console.log("Checked " + links.length + " manuscript and map references in the reduction notes.");
const assets = new Set([...html.matchAll(/(?:href|src)="\.\/([^"]+)"/g)].map(m => m[1]));
assert.deepEqual(fs.readdirSync(dir).sort(), ["index.html", ".nojekyll", ...assets].sort(),
  "Review the files that would be published by Pages");
for (const file of assets) assert(fs.lstatSync(path.join(dir, file)).isFile(), file);
for (const cycles of [false, true]) {
  const groups = Array.from(orbitDrawing(cycles).matchAll(/<g [^>]*>(.*?)<\/g>/gs),
    m => (m[1].match(/<circle /g) || []).length);
  assert.deepEqual(groups, cycles ? [257, 255, 2] : [257, 257]);
}
console.log(`Checked ${steps.length} steps, ${edges.length} directed edges and ${cited.size} sources.`);
console.log("Both diagrams contain 514 roots. Pages contains only the site files.");

// Inline the same assets as the site. Inline scripts ignore defer, so place
// them after the document in their original order.
const scripts = [];
const icon = "data:image/svg+xml;base64," + Buffer.from(read("mark.svg")).toString("base64");
const preview = html
  .replaceAll("./mark.svg", icon)
  .replace('<link rel="stylesheet" href="./style.css">', () => {
    const css = read("style.css");
    assert(!/<\/style|@import|url\(/i.test(css), "Review the stylesheet for offline use");
    return `<style>\n${css}</style>`;
  })
  .replace(/^  <script src="\.\/([^"]+)" defer><\/script>\n/gm, (_, file) => {
    const js = read(file);
    assert(!/<\/script/i.test(js), "Cannot inline " + file);
    scripts.push(`<script>\n${js}</script>`);
    return "";
  })
  .replace("</body>", () => scripts.join("\n") + "\n</body>");
assert(!/(?:href|src)="\.\//.test(preview), "A local asset still needs to be embedded");
const output = path.join(__dirname, "ramified-at-2.html");
if (process.argv.includes("--write-preview")) fs.writeFileSync(output, preview);
assert(fs.existsSync(output) && fs.readFileSync(output, "utf8") === preview,
  "Regenerate the offline copy with node writeup/check-explorer.cjs --write-preview");
console.log("The standalone HTML matches the site.");
