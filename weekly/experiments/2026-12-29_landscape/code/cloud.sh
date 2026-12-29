set -euo pipefail
cd "$(dirname "$0")/../.."
D=2026-12-29
L=${D}_landscape
curl -fLsS --retry 3 "$(awk '$1=="wipo"{print $2}' "$L/input/urls")" -o "$L/input/wipo"
bash "${D}_source-figures/code/build.sh"
python "${D}_explainer/code/revise.py"
python "${D}_field-map/code/map.py"
bash "$L/code/run.sh"
