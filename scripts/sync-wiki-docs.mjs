// Copy the canonical handbook pages to the paths used by npm, the plugin and Impeccable.
import { readFile, writeFile } from 'node:fs/promises';
import { posix } from 'node:path';

const handbook = 'openwiki/handbook/';
const files = [
  'DESIGN.md',
  'PRODUCT.md',
  'packages/db/README.md',
  'packages/db/SCHEMA.md',
  'packages/db/UPGRADING.md',
  'packages/dns-checks/README.md',
  'packages/ui/README.md',
  'plugins/ready-set-mail/README.md',
  'plugins/ready-set-mail/SETUP.md',
];
const root = new URL('../', import.meta.url);
const check = process.argv.includes('--check');
let stale = false;

for (const path of files) {
  const canonical = handbook + path;
  const markdown = await readFile(new URL(canonical, root), 'utf8');
  const header = /^---\n([\s\S]*?)\n---\n/.exec(markdown);
  if (!header) throw new Error(`Missing handbook front matter in ${canonical}`);

  const notice = `<!-- Generated from ${canonical}. Edit that page and run npm run docs:sync. -->\n`;
  // Impeccable reads the original design metadata from the start of DESIGN.md.
  const prefix = path === 'DESIGN.md'
    ? `---\n${header[1].replace(/^(?:type|title|tags):[^\n]*\n/gm, '')}\n---\n\n`
    : '';
  const folder = posix.dirname(path);
  let fence;
  const body = markdown.slice(header[0].length).split('\n').map(line => {
    const marker = /^\s*(`{3,}|~{3,})/.exec(line)?.[1];
    if (marker) {
      if (!fence) fence = marker;
      else if (marker[0] === fence[0] && marker.length >= fence.length) fence = undefined;
      return line;
    }
    if (fence) return line;
    return line.replace(/\]\(([^\s)]+)(?=[\s)])/g, (link, href) => {
      if (/^(?:[a-z][a-z0-9+.-]*:|[#/])/i.test(href)) return link;
      const pathname = href.split(/[?#]/, 1)[0];
      const suffix = href.slice(pathname.length);
      const resolved = posix.normalize(posix.join(posix.dirname(canonical), pathname));
      const target = resolved.startsWith(handbook) ? resolved.slice(handbook.length) : resolved;
      const rebased = posix.relative(folder, target);
      return `](${rebased}${pathname.endsWith('/') ? '/' : ''}${suffix}`;
    });
  }).join('\n');
  const output = prefix + notice + '\n' + (path === 'DESIGN.md' ? body.replace(/^\n/, '') : body);
  const destination = new URL(path, root);
  if (check) {
    if (await readFile(destination, 'utf8') !== output) {
      console.error(`${path} is out of date. Run npm run docs:sync.`);
      stale = true;
    }
  } else {
    await writeFile(destination, output);
  }
}

if (stale) process.exitCode = 1;
