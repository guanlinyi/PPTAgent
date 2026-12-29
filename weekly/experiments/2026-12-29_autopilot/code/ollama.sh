set -euo pipefail
export OLLAMA_NO_CLOUD=1 OLLAMA_CONTEXT_LENGTH=8192 OLLAMA_NUM_PARALLEL=1
mkdir "$RUNNER_TEMP/ollama"
curl -fsSL --retry 3 https://github.com/ollama/ollama/releases/download/v0.40.26/ollama-linux-amd64.tar.zst | tar --zstd -x -C "$RUNNER_TEMP/ollama"
export PATH="$RUNNER_TEMP/ollama/bin:$PATH"
ollama serve >"$RUNNER_TEMP/ollama.log" 2>&1 &
sleep 4
ollama pull "$MODEL" >"$RUNNER_TEMP/pull" 2>&1 || ollama pull "$MODEL" >"$RUNNER_TEMP/pull" 2>&1 || { tail -c 500 "$RUNNER_TEMP/pull"; exit 1; }
ollama show "$MODEL" | sed -n '1,24p'
