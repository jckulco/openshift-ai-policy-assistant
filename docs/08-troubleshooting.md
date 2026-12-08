# 08 · Troubleshooting

| Síntoma | Causa | Solución |
|---|---|---|
| Pod `OOMKilled` | Perfil por defecto 8 GiB | `scripts/02-patch-resources.sh` (16 GiB / 8 CPU) |
| Deployment sin pods | Escalado a 0 a mano | `oc scale deploy/granite-3-1-2b-instruct-predictor --replicas=1 -n asistente-de-politicas` |
| `oc create token ...` falla: SA no existe | Nombre equivocado | Usa `granite-3-1-2b-instruct-sa` |
| 401 en la API | Token expirado | `source scripts/env.sh` |
| `KeyError: 'URL'` | Variables no exportadas | `source scripts/env.sh` (no `./`) |
| `logs --previous` falla con `--all-containers` | storage-initializer no tiene corrida previa | `-c kserve-container --previous` |
| Resultados mezclados y lentos | Varias evaluaciones en paralelo | `pkill -f run_tests.sh` y lanza una sola |
| Primera respuesta muy lenta | Prefill en frío (~84 s) | Calienta antes; el orden prompt→docs→pregunta habilita caché |
| Respuestas truncadas | `max_tokens=120` | `MAX_TOKENS=200 python3 ask.py ...` (más lento) |
| Error TLS | CA propia de la ruta | `export INSECURE=1` |
| DSC rechaza un campo | Cambió el schema | Compara con `alm-examples` del CSV (docs/03) |
| Warm-up cancelado con Ctrl+C | — | Espera 4–6 min; no uses "Hola" para calentar |
