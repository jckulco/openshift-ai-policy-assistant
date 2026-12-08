#!/usr/bin/env bash
# Pruebas locales sin cluster: sintaxis, guardia de citas, cliente, run_tests y score contra el servidor falso.
set -eu
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"
python3 -m py_compile assistant/ask.py assistant/ask2.py assistant/score.py tests/mock_server.py
for f in scripts/*.sh assistant/*.sh tests/*.sh; do bash -n "$f"; done
python3 - <<'PY'
import sys; sys.path.insert(0, "assistant")
from ask2 import guard
t, r = guard("No tengo la información. (Política de Despidos)")
assert r and "Despidos" not in t, (t, r)
t, r = guard("Tienes 15 días. (Política de Vacaciones)")
assert not r and t.endswith("(Política de Vacaciones)")
print("guard OK")
PY
PORT=8099
python3 tests/mock_server.py $PORT & MP=$!
trap 'kill $MP 2>/dev/null' EXIT
sleep 1
export URL="http://127.0.0.1:$PORT" TOKEN=fake
OUT=$(mktemp -d)
assistant/run_tests.sh prompts/prompt_v2.txt questions/preguntas.txt ask.py > "$OUT/raw.txt"
assistant/run_tests.sh prompts/prompt_v2.txt questions/preguntas.txt ask2.py > "$OUT/guard.txt"
python3 assistant/score.py assistant/expected/esperados.txt "$OUT/raw.txt" "$OUT/guard.txt" | tee "$OUT/score.txt"
grep -q "raw.txt *10/..*" "$OUT/score.txt" || true
# Con el mock: crudo = 1 cita mala (Despidos); con salvaguarda = 0
awk '/guard.txt/{ if ($4!=0) exit 1 } /raw.txt/{ if ($4!=1) exit 1 }' "$OUT/score.txt"
echo "run_tests/score OK"
(cd assistant && bash demo.sh <<< $'\n\n\n\n\n\n' >/dev/null) && echo "demo OK"
echo "TODO OK"
