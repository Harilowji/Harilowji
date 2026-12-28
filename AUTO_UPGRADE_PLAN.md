# AUTO_UPGRADE_PLAN — `Harilowji-main` (GitHub Profile)

Branch: `agy-auto-upgrade` (baseline `README.md` preserved in `8e2c0bb`)
Audit Date: 2026-12-28

## P0 — Workflow Concurrency & Reliability Fixes
1. **Simultaneous Midnight UTC Cron & Non-Fast-Forward Push Races (`.github/workflows/{main,grs,metrics}.yml`)**:
   - All 3 workflows fired simultaneously at `cron: "0 0 * * *"` (peak GitHub Actions queue delay) and both `grs.yml` and `metrics.yml` pushed to `main` without concurrency serialization, risking concurrent push rejection.
   - **Fix**:
     - Stagger schedules off `00:00 UTC` peak: `main.yml` → `35 2,8,14 * * *` (3x/day, offset 35m), `grs.yml` → `15 3,15 * * *` (2x/day), `metrics.yml` → `45 4 * * *` (daily).
     - Add shared `concurrency` group `github-profile-main-commit` (`cancel-in-progress: false`) across `grs.yml` and `metrics.yml`, plus `snake-output` for `main.yml`.
     - Add explicit `timeout-minutes` to `grs.yml` (5m) and `metrics.yml` (10m).
2. **Unbounded `curl` & Unchecked Git Commit/Push in `grs.yml`**:
   - `curl` lacked connection/max timeout flags and `git push` lacked `git pull --rebase` + clean staged-diff check.
   - **Fix**: Add `--connect-timeout 15 --max-time 30`, guard commit with `git diff --cached --quiet`, and rebase onto `origin/main` before pushing.

## P1 — Asset & Link Hygiene
- Verified all local assets referenced by `README.md` exist and are valid (`.github/assets/shadow_atomic_banner.gif`, `.github/assets/stats.svg`, `.github/assets/profile-activity-graph.svg`).
- Manual cleanup note: `sung_jin_woo_banner.gif` (3.7 MB) is byte-identical in size to `shadow_atomic_banner.gif` and currently unreferenced in `README.md` (kept untouched so no user media is deleted without approval).

## P2 — High-Impact Practical Upgrades
1. **Zero-Dependency Profile & Workflow Validator (`scripts/validate.mjs`)**: Checks all workflows for staggered crons, concurrency, timeouts, and verifies every local asset/SVG/link in `README.md`.
2. **Local GitHub-Style Profile Preview Server (`scripts/preview.mjs`)**: Renders `README.md` with GitHub Dark/Light theme switcher, live local GIF/SVG assets, and asset health badge on `http://127.0.0.1:4175/` for real-screen visual inspection.
3. **Automated Test Suite (`tests/profile.test.mjs`)**: Verifies workflows, assets, and HTML preview rendering via `node --test`.
