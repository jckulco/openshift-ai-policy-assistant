#!/usr/bin/env bash
# Comparacion antes/despues (v1 vs v2) para dos preguntas + tabla de metricas de referencia.
cd "$(dirname "$0")"
for q in "¿Cuánto me dan de apoyo de internet?" "¿Me van a pagar aguinaldo?"; do
  for v in v1 v2; do
    echo "----- $v | $q"
    python3 ask.py "prompts/prompt_${v}.txt" "$q"
  done
done
echo; echo "Tabla de metricas (resultados guardados):"
REF="${REF:-results}"
python3 score.py expected/esperados.txt $REF/resultados_v1.txt $REF/resultados_v2.txt
