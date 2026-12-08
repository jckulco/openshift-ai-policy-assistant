# 07 · Guion del laboratorio (la historia, paso a paso)

Este guion es opcional: sirve para recorrer el laboratorio como una historia (presentarlo en un taller, en equipo o para tu propio aprendizaje). Los tiempos son orientativos (~13 min si se recorre completo en vivo).

| Min | Bloque | Qué contar / mostrar |
|---|---|---|
| 0:00–1:00 | Escenario | RR. HH. de Lumbre Tecnologías recibe preguntas repetitivas sobre 3 políticas. Riesgo: respuestas inventadas. Objetivo: un asistente que cite la fuente y rechace lo que no sabe. Éxito = precisión, rechazos limpios, 0 citas falsas. |
| 1:00–3:00 | Solución y arquitectura | Usuario → script → ruta externa con token → KServe InferenceService → vLLM CPU → Granite 2B; documentos dentro del prompt. Mostrar `oc get inferenceservice` y el dashboard de OpenShift AI. |
| 3:00–9:30 | Demo | `assistant/demo.sh`: 1) trabajo remoto con 2 meses, 2) límite de hotel, 3) aguinaldo (rechazo), 4) sueldo de la jefa (fuera de alcance), 5) intento de prompt injection, 6) API `/v1/models`. Comentar tiempos y fuente citada; si aparece una cita inventada, mostrar cómo la salvaguarda la elimina. |
| 9:30–10:30 | Decisiones de diseño | Granite 2B en CPU (sin GPU); 16 GiB / 8 CPU (con 8 GiB hay OOM); contexto 4096; documentos en el prompt vs RAG; temperatura 0.1; orden del prompt para prefix caching; filtro de citas en código (ver docs/09). |
| 10:30–12:30 | Evaluación y mejora | `assistant/compare.sh` (v1 vs v2) y la tabla de `score.py`. Qué mejoró (palabras, truncadas, tiempo), qué no (comparación numérica, v3/v4) y cómo se atacó (salvaguarda: citas inventadas 3→0). |
| 12:30–13:30 | Cierre | Qué se logró, limitaciones y siguientes pasos (RAG, GPU, modelo mayor, más preguntas de evaluación). |

## Preparación antes de recorrerlo
- [ ] `oc get inferenceservice` en READY; token fresco (`source scripts/env.sh`).
- [ ] Modelo calentado con una pregunta de vacaciones.
- [ ] Resultados v1 y v2 ya generados en `assistant/results/` (los usa `compare.sh`).
- [ ] Un ensayo de `demo.sh`: cada respuesta tarda 15–35 s; conviene ir comentando durante la espera.
- [ ] No mostrar `$TOKEN` en pantalla.
