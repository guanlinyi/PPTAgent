#!/usr/bin/env bash
set -euo pipefail
base=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
out="$base/output"
mkdir -p "$out"
python "$M/scripts/attribution_guard.py"
python "$M/scripts/project_manager.py" init agents --format ppt169 --quick-generate --dir "$work"
p=$(echo "$work"/agents_*)
python "$base/code/deck.py" "$p"
python "$M/scripts/project_manager.py" quick-verify "$p" --no-notes --no-animations
python "$M/scripts/svg_to_pptx.py" "$p" --publish-draft
cp "$p"/exports/*.pptx "$out/AI-Agents.pptx"
cp "$p/validation/preview/draft.pdf" "$out/AI-Agents.pdf"
cp "$p/validation/preview/contact_sheet.png" "$out/preview.png"
python - "$base" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1])
d=json.loads((p/'input/brief.json').read_text())
(p/'output/sources.md').write_text('# AI 热点前瞻 · 2026.12.21 至 12.27\n\n'+'\n\n'.join(f'## 第 {i} 页 · {r[1]}\n\n{r[2]}\n\n{r[3]}\n\n[{r[5]}]({r[6]})' for i,r in enumerate(d,3)))
PY
