#!/usr/bin/env bash
# Uso: ./evaluate.sh v2          -> corre el set principal con prompts/prompt_v2.txt (ask.py)
#      ./evaluate.sh v2 guard    -> igual pero con ask2.py (salvaguarda de citas)
# Guarda en results/resultados_<v>[_guard].txt y muestra la tabla.
set -eu
cd "$(dirname "$0")"
V="${1:?version: v1|v2|v3|v4}"; MODE="${2:-}"
PY=ask.py; SUF="$V"
[ "$MODE" = "guard" ] && PY=ask2.py && SUF="${V}_guard"
mkdir -p results
OUT="results/resultados_${SUF}.txt"
./run_tests.sh "prompts/prompt_${V}.txt" questions/preguntas.txt "$PY" | tee "$OUT"
echo; python3 score.py expected/esperados.txt "$OUT"
