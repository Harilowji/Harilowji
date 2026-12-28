import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');

export function validateProfileRepo(rootDir = ROOT) {
  const errors = [];
  const warnings = [];
  const checkedAssets = [];

  const readmePath = resolve(rootDir, 'README.md');
  if (!existsSync(readmePath)) {
    errors.push('README.md is missing');
    return { ok: false, errors, warnings, checkedAssets };
  }
  const readme = readFileSync(readmePath, 'utf8');

  // 1. Validate local src/href references in README.md
  const srcMatches = [...readme.matchAll(/\b(?:src|srcset)=["']([^"']+)["']/gi)];
  for (const m of srcMatches) {
    const ref = m[1].trim();
    if (/^https?:\/\//i.test(ref)) {
      try {
        new URL(ref);
      } catch {
        errors.push(`Malformed remote image URL in README.md: ${ref}`);
      }
      continue;
    }
    const target = resolve(rootDir, ref);
    if (!existsSync(target)) {
      errors.push(`Missing local README asset: ${ref}`);
    } else {
      checkedAssets.push(ref);
      if (ref.toLowerCase().endsWith('.svg')) {
        const svgContent = readFileSync(target, 'utf8');
        if (!/<svg\b/i.test(svgContent)) {
          errors.push(`Invalid SVG content in ${ref}`);
        }
      }
    }
  }

  // 2. Validate workflows: staggered non-midnight crons, concurrency, timeout-minutes
  const wfDir = resolve(rootDir, '.github', 'workflows');
  const seenCrons = new Map();
  if (!existsSync(wfDir)) {
    errors.push('.github/workflows directory is missing');
  } else {
    for (const file of readdirSync(wfDir).filter((f) => /\.ya?ml$/i.test(f))) {
      const text = readFileSync(resolve(wfDir, file), 'utf8');
      const cronMatch = text.match(/cron:\s*["']([^"']+)["']/);
      if (!cronMatch) {
        errors.push(`Workflow ${file} missing cron schedule`);
      } else {
        const cronExpr = cronMatch[1].trim();
        if (cronExpr === '0 0 * * *') {
          errors.push(`Workflow ${file} still uses peak midnight UTC cron "0 0 * * *"`);
        }
        if (seenCrons.has(cronExpr)) {
          errors.push(`Cron collision between ${file} and ${seenCrons.get(cronExpr)}: "${cronExpr}"`);
        }
        seenCrons.set(cronExpr, file);
      }
      if (!/\bconcurrency:\s*/.test(text)) {
        errors.push(`Workflow ${file} missing concurrency guard`);
      }
      if (!/\btimeout-minutes:\s*\d+/.test(text)) {
        errors.push(`Workflow ${file} missing timeout-minutes`);
      }
      if (!/\bworkflow_dispatch:\s*/.test(text)) {
        warnings.push(`Workflow ${file} missing workflow_dispatch`);
      }
    }
  }

  return {
    ok: errors.length === 0,
    errors,
    warnings,
    checkedAssets,
    cronCount: seenCrons.size,
  };
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const res = validateProfileRepo();
  console.log(JSON.stringify(res, null, 2));
  process.exit(res.ok ? 0 : 1);
}
