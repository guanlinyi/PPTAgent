#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
mkdir -p input output
python code/fetch.py
python code/figures.py
D=$(mktemp -d)
echo "$D" >output/workdir
python "$M/scripts/attribution_guard.py"
python "$M/scripts/project_manager.py" init figweekly --format ppt169 --quick-generate --dir "$D"
p=$(echo "$D"/figweekly*)
mkdir -p "$p"/{images,notes}
python code/report.py "$p"
python "$M/scripts/project_manager.py" quick-verify "$p" --with-notes --no-animations
python "$M/scripts/svg_to_pptx.py" "$p" --publish-draft
python code/finish.py "$p"
soffice -env:UserInstallation=file://"$D"/office --headless --convert-to pdf --outdir output output/AI-weekly.pptx
python code/qa.py
