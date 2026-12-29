set -eu
cd "$(dirname "$0")/.."
python code/build.py
soffice -env:UserInstallation=file://$(mktemp -d) --headless --convert-to pdf --outdir output output/AI-landscape.pptx 2>output/render.log
python code/check.py
