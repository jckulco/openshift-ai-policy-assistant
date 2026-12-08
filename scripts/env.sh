#!/usr/bin/env bash
# Uso:  source scripts/env.sh     (NO lo ejecutes con ./ porque no exportaria al shell)
# Exporta URL y TOKEN. NUNCA muestres $TOKEN en pantalla.
NS="${NS:-asistente-de-politicas}"
IS="${IS:-granite-3-1-2b-instruct}"
HOST=$(oc get inferenceservice "$IS" -n "$NS" -o jsonpath='{.status.url}' 2>/dev/null)
if [ -z "$HOST" ]; then
  HOST="https://$(oc get route "$IS" -n "$NS" -o jsonpath='{.spec.host}')"
fi
export URL="$HOST"
export TOKEN=$(oc create token "${IS}-sa" -n "$NS" --duration=8h)
echo "URL=$URL  (TOKEN exportado, 8h)"
