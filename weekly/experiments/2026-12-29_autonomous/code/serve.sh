set -euo pipefail
export OLLAMA_NO_CLOUD=1 OLLAMA_CONTEXT_LENGTH=8192 OLLAMA_NUM_PARALLEL=1
mkdir -p "$RUNNER_TEMP/ollama"
curl -fsSL --retry 2 https://github.com/ollama/ollama/releases/download/v0.40.26/ollama-linux-amd64.tar.zst | tar --zstd -x -C "$RUNNER_TEMP/ollama"
export PATH="$RUNNER_TEMP/ollama/bin:$PATH"
ollama serve >"$RUNNER_TEMP/server.log" 2>&1 &
sleep 4
free -m; df -h /; nproc; lscpu | grep 'Model name'
case "$MODEL" in
  q30-2507) name=Qwen3-30B-A3B-Instruct-2507; q=Q2_K; rev=eea7b2be5805a5f151f8847ede8e5f9a9284bf77; checksum=50a46f567cf1f4d687f9d5b8d4641654e71a4cfb7b02baab479dedc0bd05d3d3;;
  q35) name=Qwen3.5-35B-A3B; q=UD-IQ2_M; rev=bc014a17be43adabd7066b7a86075ff935c6a4e2; checksum=187b5bbb81d7ec1dc228cb04120302cc0d486cb3c988501af87e5f02e15ace0e;;
esac
if [[ -n "${checksum:-}" ]]; then
  curl -fsSL --retry 3 "https://huggingface.co/unsloth/$name-GGUF/resolve/$rev/$name-$q.gguf" -o "$RUNNER_TEMP/m.gguf"
  echo "$checksum  $RUNNER_TEMP/m.gguf" | sha256sum -c -
  echo "FROM $RUNNER_TEMP/m.gguf" >"$RUNNER_TEMP/Modelfile"
  ollama create "$MODEL" -f "$RUNNER_TEMP/Modelfile" >"$RUNNER_TEMP/create" 2>&1 || { tail -c 500 "$RUNNER_TEMP/create"; exit 1; }
else
  ollama pull "$MODEL" >"$RUNNER_TEMP/first" 2>&1 || ollama pull "$MODEL" >"$RUNNER_TEMP/pull" 2>&1 || { tail -c 450 "$RUNNER_TEMP/pull"; exit 1; }
fi
ollama list
