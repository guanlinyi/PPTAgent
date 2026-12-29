set -euo pipefail
w=$(mktemp -d)
python "$M/scripts/attribution_guard.py"
python "$M/scripts/project_manager.py" init roundup --format ppt169 --quick-generate --dir "$w"
p=$(echo "$w"/roundup_*)
python "$EXP/code/compile.py" "$p"
python "$M/scripts/project_manager.py" quick-verify "$p" --no-notes --no-animations
python "$M/scripts/svg_to_pptx.py" "$p" --publish-draft
cp "$p"/exports/*.pptx "$EXP/output/index.pptx"
export DRAFT_DIR="$GITHUB_WORKSPACE/$EXP/output"
python observatory/code/build.py
soffice -env:UserInstallation=file://"$w"/office --headless --convert-to pdf --outdir "$EXP/output" "$EXP/output/papers.pptx"
python "$EXP/code/check.py"
