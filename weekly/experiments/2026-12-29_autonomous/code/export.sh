#!/usr/bin/env bash
set -euo pipefail
base=$(cd "$(dirname "$0")/.." && pwd)
src="$1"
out="$2"
work=$(mktemp -d)
mkdir -p "$out"
python "$M/scripts/attribution_guard.py"
python "$M/scripts/project_manager.py" init report --format ppt169 --quick-generate --dir "$work"
p=$(echo "$work"/report_*)
python "$base/code/publish.py" "$src" "$p" "$out"
python "$M/scripts/project_manager.py" quick-verify "$p" --no-notes --no-animations
python "$M/scripts/svg_to_pptx.py" "$p" --publish-draft
cp "$p"/exports/*.pptx "$out/weekly.pptx"
cp "$p/validation/preview/draft.pdf" "$out/weekly.pdf"
cp "$p/validation/preview/contact_sheet.png" "$out/preview.png"
cp "$p/validation/svg_quality_report.json" "$out/qa.json"
