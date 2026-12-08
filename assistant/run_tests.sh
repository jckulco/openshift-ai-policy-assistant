#!/usr/bin/env bash
# Uso: ./run_tests.sh prompts/prompt_v2.txt [questions/preguntas.txt] [script.py]
# Requiere URL y TOKEN en el entorno (source ../scripts/env.sh). Salida por stdout.
# Ejecuta SOLO UN trabajo a la vez: varios en paralelo mezclan salidas y alentan el modelo.
set -u
cd "$(dirname "$0")"
PROMPT="${1:?prompt}"; QS="${2:-questions/preguntas.txt}"; PY="${3:-ask.py}"
while IFS= read -r q; do
  [ -z "$q" ] && continue
  echo "=== $q"
  python3 "$PY" "$PROMPT" "$q"
done < "$QS"
