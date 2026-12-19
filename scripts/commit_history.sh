#!/usr/bin/env bash
set -euo pipefail

RELEASE_TAG="${1:-v0.1.0}"
REMOTE="${2:-origin}"
BRANCH="${3:-main}"

commit_at() {
  local date_iso="$1"
  local msg="$2"
  shift 2
  git add "$@"
  GIT_AUTHOR_DATE="$date_iso" GIT_COMMITTER_DATE="$date_iso" git commit -m "$msg"
}

git branch -M "$BRANCH"

commit_at "2026-12-17T10:15:00+05:30" "chore: initialize project, pyproject, and nix flake" pyproject.toml flake.nix flake.lock README.md
commit_at "2026-12-17T18:40:00+05:30" "feat: add canonical AQI domain schema" aqi_suite/__init__.py aqi_suite/domain/
commit_at "2026-12-18T11:20:00+05:30" "feat: add CSV and Open-Meteo ingestion adapters" aqi_suite/ingestion/ data/samples/
commit_at "2026-12-18T20:05:00+05:30" "feat: add NumPy/Pandas analysis and anomaly engine" aqi_suite/analysis/
commit_at "2026-12-19T09:30:00+05:30" "feat: add Tkinter AQI app and report generator" aqi_suite/reporting/ aqi_suite/ui/ aqi_suite/main.py
commit_at "2026-12-19T12:00:00+05:30" "test: add end-to-end AQI pipeline test" tests/
commit_at "2026-12-19T12:45:00+05:30" "chore: add dated commit history script" scripts/commit_history.sh

git push -u "$REMOTE" "$BRANCH"

commit_at "2026-12-19T13:00:00+05:30" "ci: add Linux/macOS Nix and Windows PyInstaller release workflow" .github/workflows/release.yml
git push "$REMOTE" "$BRANCH"

GIT_COMMITTER_DATE="2026-12-19T13:05:00+05:30" git tag -a "$RELEASE_TAG" -m "Release $RELEASE_TAG"
git push "$REMOTE" "$RELEASE_TAG"
