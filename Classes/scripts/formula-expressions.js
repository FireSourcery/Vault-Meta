// Dataview view: shows the expression of every formula listed in a class note's
// "## Formulas" table, read from the Base each row links, so the class never copies it.
// Call it from the class note:
//   ```dataviewjs
//   await dv.view("Meta/Classes/scripts/formula-expressions")
//   ```

const app = dv.app;
const here = dv.current().file.path;
const note = await dv.io.load(here);

// The "## Formulas" section, up to the next level 2 heading.
const section = (note.split(/^## Formulas[^\n]*\n/m)[1] ?? "").split(/^## /m)[0];

// Its table rows as cells; a cell's \| belongs to a link alias, not a column break.
const rows = section.split(/\r?\n/)
  .map(l => l.trim())
  .filter(l => l.startsWith("|") && !/^\|\s*:?-/.test(l))
  .map(l => l.replace(/^\||\|$/g, "").split(/(?<!\\)\|/).map(c => c.trim()))
  .filter(c => /`[^`]+`/.test(c[0] ?? ""));

if (rows.length === 0) {
  dv.paragraph("No formulas listed above.");
  return;
}

const sources = new Map();
async function baseText(file) {
  if (!sources.has(file.path)) sources.set(file.path, await app.vault.cachedRead(file));
  return sources.get(file.path);
}

// The value of `name` under the Base's top-level `formulas:` key, unquoted.
function expression(src, name) {
  const block = (src.split(/^formulas:[^\n]*\n/m)[1] ?? "").split(/^\S/m)[0];
  const lines = block.split(/\r?\n/);
  const i = lines.findIndex(l => l.startsWith(`  ${name}:`));
  if (i < 0) return null;
  const parts = [lines[i].slice(name.length + 3).trim()];
  for (const l of lines.slice(i + 1)) {
    if (/^ {4,}\S/.test(l)) parts.push(l.trim()); else break;
  }
  let value = parts.join("\n");
  if (/^'.*'$/s.test(value)) value = value.slice(1, -1).replace(/''/g, "'");
  else if (/^".*"$/s.test(value)) { try { value = JSON.parse(value); } catch {} }
  return value;
}

for (const cells of rows) {
  const name = cells[0].match(/`([^`]+)`/)[1];
  const links = [...(cells[1] ?? "").matchAll(/\[\[([^\]|\\#]+)/g)].map(m => m[1]);

  // One block per distinct expression; Bases that agree share it.
  const byExpression = new Map();
  for (const link of links) {
    const file = app.metadataCache.getFirstLinkpathDest(link, here);
    const label = file ? `[[${file.path}|${file.basename}]]` : `${link} (not found)`;
    const value = file ? expression(await baseText(file), name) : null;
    const key = value ?? "";
    if (!byExpression.has(key)) byExpression.set(key, []);
    byExpression.get(key).push(label);
  }

  for (const [value, labels] of byExpression) {
    dv.paragraph(`**\`${name}\`** · ${labels.join(", ")}`);
    if (value) dv.paragraph("```js\n" + value + "\n```");
    else dv.paragraph("> [!warning] Not in this Base's `formulas`.");
  }
}
