import http from 'node:http';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { dirname, extname, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
import { validateProfileRepo } from './validate.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.gif': 'image/gif',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.css': 'text/css; charset=utf-8',
};

function inlineMarkdown(line) {
  return line
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/\[([^\]]+)\]\((https?:\/\/[^)]+|mailto:[^)]+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>');
}

export function renderReadmeToHtml(md) {
  const lines = md.replace(/\r\n/g, '\n').split('\n');
  const out = [];
  let inTable = false;
  let inRawHtml = false;
  let rawTag = '';

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    const trimmed = line.trim();

    if (inRawHtml) {
      out.push(line);
      if (new RegExp(`</${rawTag}>`, 'i').test(trimmed)) {
        inRawHtml = false;
        rawTag = '';
      }
      continue;
    }

    if (/^<(div|p|picture)\b/i.test(trimmed)) {
      if (inTable) {
        out.push('</tbody></table>');
        inTable = false;
      }
      const tag = trimmed.match(/^<(div|p|picture)\b/i)[1];
      out.push(line);
      if (!new RegExp(`</${tag}>`, 'i').test(trimmed)) {
        inRawHtml = true;
        rawTag = tag;
      }
      continue;
    }

    if (trimmed.startsWith('|') && trimmed.endsWith('|')) {
      const cells = trimmed.slice(1, -1).split('|').map((c) => c.trim());
      if (!inTable) {
        const nextLine = (lines[i + 1] || '').trim();
        if (/^\|[\s:|-]+\|$/.test(nextLine)) {
          out.push('<div class="table-wrap"><table><thead><tr>' + cells.map((c) => `<th>${inlineMarkdown(c)}</th>`).join('') + '</tr></thead><tbody>');
          inTable = true;
          i++; // skip separator row
          continue;
        }
      } else {
        out.push('<tr>' + cells.map((c) => `<td>${inlineMarkdown(c)}</td>`).join('') + '</tr>');
        continue;
      }
    } else if (inTable) {
      out.push('</tbody></table></div>');
      inTable = false;
    }

    if (!trimmed) continue;
    if (trimmed.startsWith('### ')) {
      out.push(`<h3>${inlineMarkdown(trimmed.slice(4))}</h3>`);
    } else if (trimmed.startsWith('## ')) {
      out.push(`<h2>${inlineMarkdown(trimmed.slice(3))}</h2>`);
    } else if (trimmed.startsWith('# ')) {
      out.push(`<h1>${inlineMarkdown(trimmed.slice(2))}</h1>`);
    } else {
      out.push(`<p>${inlineMarkdown(trimmed)}</p>`);
    }
  }
  if (inTable) out.push('</tbody></table></div>');
  return out.join('\n');
}

export function buildPreviewPage(rootDir = ROOT) {
  const md = readFileSync(resolve(rootDir, 'README.md'), 'utf8');
  const bodyHtml = renderReadmeToHtml(md);
  const report = validateProfileRepo(rootDir);
  const badgeClass = report.ok ? 'badge-ok' : 'badge-err';
  const badgeText = report.ok
    ? `✓ ${report.checkedAssets.length} Local Assets • ${report.cronCount} Staggered Workflows`
    : `✕ ${report.errors.length} Validation Issue(s)`;

  return `<!doctype html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Harilowji — GitHub Profile Preview</title>
  <style>
    :root {
      --bg: #0d1117; --card: #161b22; --border: #30363d; --text: #e6edf3;
      --muted: #8b949e; --link: #58a6ff; --code-bg: rgba(110,118,129,0.25);
      --row-alt: rgba(255,255,255,0.03);
    }
    html[data-theme="light"] {
      --bg: #ffffff; --card: #f6f8fa; --border: #d0d7de; --text: #1f2328;
      --muted: #656d76; --link: #0969da; --code-bg: rgba(175,184,193,0.25);
      --row-alt: rgba(0,0,0,0.02);
    }
    * { box-sizing: border-box; }
    body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; transition: background 0.2s, color 0.2s; }
    .toolbar { position: sticky; top: 0; z-index: 10; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; padding: 12px 24px; background: var(--card); border-bottom: 1px solid var(--border); }
    .toolbar-left { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
    .toolbar-title { font-weight: 700; font-size: 0.95rem; }
    .badge { font-size: 0.78rem; font-weight: 700; padding: 4px 10px; border-radius: 999px; }
    .badge-ok { background: rgba(35,134,54,0.22); color: #3fb950; border: 1px solid rgba(63,185,80,0.45); }
    .badge-err { background: rgba(248,81,73,0.22); color: #f85149; border: 1px solid rgba(248,81,73,0.45); }
    .btn { cursor: pointer; padding: 6px 14px; border-radius: 8px; border: 1px solid var(--border); background: var(--bg); color: var(--text); font-weight: 600; font-size: 0.84rem; }
    .btn:hover { border-color: var(--link); }
    main { max-width: 980px; margin: 24px auto 48px; padding: 28px; background: var(--bg); border: 1px solid var(--border); border-radius: 12px; }
    h1, h2, h3 { border-bottom: 1px solid var(--border); padding-bottom: 0.3em; margin-top: 1.5em; }
    h1 { margin-top: 0.8em; }
    a { color: var(--link); text-decoration: none; }
    a:hover { text-decoration: underline; }
    code { background: var(--code-bg); padding: 2px 6px; border-radius: 6px; font-size: 0.88em; }
    img { max-width: 100%; height: auto; border-radius: 6px; }
    .table-wrap { overflow-x: auto; margin: 14px 0; }
    table { width: 100%; border-collapse: collapse; font-size: 0.92rem; }
    th, td { padding: 10px 12px; border: 1px solid var(--border); text-align: left; vertical-align: top; }
    thead th { background: var(--card); font-weight: 600; }
    tbody tr:nth-child(even) { background: var(--row-alt); }
  </style>
</head>
<body>
  <header class="toolbar">
    <div class="toolbar-left">
      <span class="toolbar-title">Harilowji / README.md Preview</span>
      <span id="validation-badge" class="badge ${badgeClass}">${badgeText}</span>
    </div>
    <button id="btn-toggle-theme" type="button" class="btn" aria-label="Switch Dark or Light GitHub preview theme">☀️ Light Mode</button>
  </header>
  <main class="markdown-body">${bodyHtml}</main>
  <script>
    const btn = document.getElementById('btn-toggle-theme');
    btn.addEventListener('click', () => {
      const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
      document.documentElement.dataset.theme = next;
      btn.textContent = next === 'dark' ? '☀️ Light Mode' : '🌙 Dark Mode';
    });
  </script>
</body>
</html>`;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const port = Number(process.env.PORT || 4175);
  const server = http.createServer((req, res) => {
    const reqUrl = new URL(req.url || '/', 'http://127.0.0.1');
    const pathname = decodeURIComponent(reqUrl.pathname);

    if (pathname === '/' || pathname === '/index.html') {
      const html = buildPreviewPage(ROOT);
      res.writeHead(200, { 'Content-Type': MIME['.html'], 'Cache-Control': 'no-store' });
      res.end(html);
      return;
    }

    const filePath = resolve(ROOT, '.' + pathname);
    if (!filePath.startsWith(ROOT + sep) || !existsSync(filePath) || !statSync(filePath).isFile()) {
      res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('Not found');
      return;
    }

    const ext = extname(filePath).toLowerCase();
    res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
    res.end(readFileSync(filePath));
  });

  server.listen(port, '127.0.0.1', () => {
    console.log(`PREVIEW_READY=http://127.0.0.1:${port}/`);
  });
}
