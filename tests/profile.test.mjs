import test from 'node:test';
import assert from 'node:assert/strict';
import { validateProfileRepo } from '../scripts/validate.mjs';
import { buildPreviewPage } from '../scripts/preview.mjs';

test('validateProfileRepo verifies staggered workflows, concurrency, timeouts, and local README assets', () => {
  const res = validateProfileRepo();
  assert.equal(res.ok, true, `Validation failed: ${res.errors.join('; ')}`);
  assert.equal(res.cronCount, 3);
  assert.ok(res.checkedAssets.includes('.github/assets/shadow_atomic_banner.gif'));
  assert.ok(res.checkedAssets.includes('.github/assets/stats.svg'));
  assert.ok(res.checkedAssets.includes('.github/assets/profile-activity-graph.svg'));
});

test('buildPreviewPage renders README sections, tables, local images, and theme switcher cleanly', () => {
  const html = buildPreviewPage();
  assert.ok(html.includes('Harilowji'));
  assert.ok(html.includes('BinBox Studio'));
  assert.ok(html.includes('OmniQuiz PRO'));
  assert.ok(html.includes('onthi-gplx'));
  assert.ok(html.includes('.github/assets/stats.svg'));
  assert.ok(html.includes('id="btn-toggle-theme"'));
});
