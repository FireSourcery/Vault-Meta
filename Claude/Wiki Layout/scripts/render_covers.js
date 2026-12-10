// Render cover images for two-layer wiki pages, inside the running Obsidian.
// Run from the vault root:
//   obsidian vault="<vault>" eval code="$(cat 'Meta/Claude/Wiki Layout/scripts/render_covers.js')"
// Settings (wiki folders, card shape, report path) come from CONFIG below.
// Set RENDER_ONLY below to a path prefix (e.g. "Motor/wiki/") to limit the run.
//
// For each page whose `cover` names an .svg:
//   - if the page embeds that .svg (![[X.svg]]), it's a drawn figure: left alone
//   - otherwise the ```mermaid block right after a `%% cover %%` line, or else the first
//     ```mermaid block, above the page's `---` is rendered with
//     Obsidian's Mermaid renderer, padded to the card's shape, given the dark-mode rule, and written to
//     <wiki>/figures/<name>.svg. A file there that this script didn't write is never
//     overwritten (reported under `kept`).
// Every ```mermaid block above the `---` of every two-layer page is rendered once as a
// check, whatever its cover; failures are reported.
// The report goes to the settings file's `report` path (see `finished`).
(async () => {
  const RENDER_ONLY = "";
  const CONFIG = "Meta/Claude/Wiki Layout/wiki-layout.toml";   // vault-relative; eval can't know this file's own place
  const cfgText = await app.vault.adapter.read(CONFIG);
  const REPORT = (cfgText.match(/^report\s*=\s*"([^"]+)"/m) || [0, ".claude/reports/render-covers.json"])[1];
  const wikis = JSON.parse(cfgText.match(/^wikis\s*=\s*(\[.*?\])/m)[1]);
  const PAD = 16;
  const RATIO = Number((cfgText.match(/^cover_ratio\s*=\s*([\d.]+)/m) || [0, 5 / 3])[1]);  // width / height
  const out = { written: [], drawn: [], kept: [], failed: [], no_mermaid: [], no_cover: [], checked: 0 };
  const MARK = "<!-- rendered by render_covers.js -->";
  // Transparent background, no theme colours. In dark mode the figure inverts its
  // brightness and keeps its hues: the same rule theme_figures.py gives drawn figures.
  const DARK_CSS = "<style>@media (prefers-color-scheme: dark) { svg { filter: invert(1) hue-rotate(180deg); } }</style>";

  const files = app.vault.getMarkdownFiles().filter(f =>
    wikis.some(w => f.path.startsWith(w + "/")) && !f.path.includes("/sources/") &&
    (!RENDER_ONLY || f.path.startsWith(RENDER_ONLY)));

  // The renderer is Obsidian's own Mermaid, reached as window.mermaid. Obsidian loads it only once a
  // page with a Mermaid diagram has been displayed; until then every render would fail the same way.
  if (!window.mermaid) out.failed.push("window.mermaid is undefined: open any page with a Mermaid diagram in Obsidian, then run again");

  for (const f of files) {
    if (!window.mermaid) break;
    const text = (await app.vault.read(f)).replace(/\r\n/g, "\n");
    const body = text.replace(/^---\n[\s\S]*?\n---\n/, "");
    const rule = body.search(/^---\s*$/m);
    if (rule < 0) continue;                       // one-layer page: nothing to check
    const visual = body.slice(0, rule);
    const found = [...visual.matchAll(/^```mermaid\n([\s\S]*?)^```/gm)];
    const blocks = found.map(m => m[1]);
    const marked = found.findIndex(m => /%%\s*cover\s*%%\s*$/.test(visual.slice(0, m.index).trimEnd()));
    const rendered = [];
    for (const [i, code] of blocks.entries()) {
      try {
        rendered.push((await window.mermaid.render("cover" + Date.now() + i, code)).svg);
        out.checked++;
      } catch (e) {
        rendered.push(null);
        out.failed.push(f.path + " #" + (i + 1) + ": " + String(e.message || e).split("\n")[0]);
      }
    }
    const fm = app.metadataCache.getFileCache(f)?.frontmatter || {};
    const cover = String(fm.cover || "").match(/^\[\[([^\]|#]+\.svg)/i);
    if (!cover) { out.no_cover.push(f.path); continue; }
    const name = cover[1].split("/").pop();
    if (visual.includes("![[" + name + "]]") || visual.includes("![[" + name + "|")) {
      out.drawn.push(f.path); continue;
    }
    if (!blocks.length) { out.no_mermaid.push(f.path); continue; }
    const first = rendered[marked >= 0 ? marked : 0];
    if (!first) continue;
    const wiki = wikis.find(w => f.path.startsWith(w + "/"));
    const dest = `${wiki}/figures/${name}`;
    if (await app.vault.adapter.exists(dest)) {
      const old = await app.vault.adapter.read(dest);
      if (!old.startsWith(MARK) && !old.includes('class="pele')) { out.kept.push(dest + " (not written by this script)"); continue; }
    }
    const vb = first.match(/viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"/);
    let svg = first;
    if (vb) {
      const [x, y, w, h] = vb.slice(1).map(Number);
      let nx = x - PAD, ny = y - PAD, nw = w + 2 * PAD, nh = h + 2 * PAD;
      // Pad to the Gallery card's shape, so `imageFit: cover` shows the whole diagram.
      if (nw / nh < RATIO) { const W = nh * RATIO; nx -= (W - nw) / 2; nw = W; }
      else { const H = nw / RATIO; ny -= (H - nh) / 2; nh = H; }
      [nx, ny, nw, nh] = [nx, ny, nw, nh].map(v => Math.round(v * 100) / 100);
      svg = svg.replace(vb[0], `viewBox="${nx} ${ny} ${nw} ${nh}"`)
        .replace(/ width="[\d.]+" height="[\d.]+"/, ` width="${nw}" height="${nh}"`)
        .replace(/(<svg[^>]*>)/, `$1${DARK_CSS}`);
    }
    svg = svg.replace(/ id="cover\d+"/, "");
    if (!(await app.vault.adapter.exists(`${wiki}/figures`))) await app.vault.createFolder(`${wiki}/figures`);
    await app.vault.adapter.write(dest, MARK + "\n" + svg + "\n");
    out.written.push(dest);
  }
  out.finished = new Date().toISOString();
  const report = JSON.stringify(out, null, 1);
  // The CLI may return before this async script ends, so the report also goes to a file.
  const reportDir = REPORT.split("/").slice(0, -1).join("/");
  if (reportDir && !(await app.vault.adapter.exists(reportDir))) await app.vault.adapter.mkdir(reportDir);
  await app.vault.adapter.write(REPORT, report + "\n");
  return report;
})()
