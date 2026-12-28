#!/usr/bin/env bash
set -euo pipefail
M=${M:?Set M to absolute skills/ppt-master directory}
src=${1:-weekly/input/2026-12-27.json}
work=$(mktemp -d)
out=weekly/output
mkdir -p "$out"
test -s "$M/SKILL.md"
python "$M/scripts/attribution_guard.py"
python "$M/scripts/project_manager.py" init weekly --format ppt169 --quick-generate --dir "$work"
p=$(echo "$work"/weekly_*)
python weekly/code/render.py "$src" "$p"
python "$M/scripts/project_manager.py" quick-verify "$p" --no-notes --no-animations
python "$M/scripts/svg_to_pptx.py" "$p" --publish-draft
cp "$p"/exports/*.pptx "$out/AI-weekly.pptx"
cp "$p/validation/preview/draft.pdf" "$out/AI-weekly.pdf"
cp "$p/validation/preview/contact_sheet.png" "$out/preview.png"
cp "$p/validation/svg_quality_report.json" "$out/checks.json"
python weekly/code/check.py "$src"
