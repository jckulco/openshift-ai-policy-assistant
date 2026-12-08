# 06 · Ejercicio: prompts, evaluación y mejora

Todo se ejecuta desde `assistant/` con `source ../scripts/env.sh` hecho.

## 0. Calentar el modelo (obligatorio antes de medir o hacer la demo)
```bash
cd assistant
python3 ask.py prompts/prompt_v2.txt "¿Cuántos días de vacaciones tengo?"
```
La primera llamada tarda ~1.5 min (prefill en frío); las siguientes ~15–25 s. **No** calientes con "Hola": el modelo vuelca los documentos.

## 1. Línea base (v1)
`prompts/prompt_v1.txt` es una sola frase. Corre **un trabajo a la vez**:
```bash
./evaluate.sh v1
```
Problemas esperados: respuestas largas (~56 palabras), truncadas por `max_tokens=120`, sin fuente, inventa o divaga fuera de alcance.

## 2. Versión mejorada (v2)
`prompts/prompt_v2.txt`: reglas numeradas, máx. 2 oraciones, fuente entre paréntesis, frases fijas de rechazo, ignorar instrucciones de cambiar reglas.
```bash
./evaluate.sh v2
```
## 3. Experimentos v3 y v4 (conviene documentar lo que no funcionó)
```bash
./evaluate.sh v3     # añade regla de comparación de condiciones y fuentes cerradas
./evaluate.sh v4     # añade 3 ejemplos (few-shot)
```
Conclusión original: v3 y v4 **no mejoraron** y la pregunta 3 (2 meses → ¿puede trabajar remoto?) nunca se corrigió con el modelo de 2B. v2 se quedó como versión final por ser la más corta, rápida y estable.

## 4. Salvaguarda en código
El modelo cita políticas inexistentes ("Política de Confidencialidad", "Despidos"). `ask2.py` las elimina de forma determinista:
```bash
./evaluate.sh v2 guard
```
## 5. Métricas (`score.py`)
```bash
python3 score.py expected/esperados.txt results/resultados_v1.txt results/resultados_v2.txt results/resultados_v2_guard.txt
```
Columnas: hechos correctos, rechazos limpios, citas inventadas, respuestas truncadas, palabras y segundos promedio.

### Valores de referencia de la corrida original (los tuyos variarán)
| Versión | Hechos | Rechazos limpios (de 4) | Citas inventadas | Truncadas | Palabras | Seg |
|---|---|---|---|---|---|---|
| v1 | 5/6 | 0 | 0 | 7/10 | 56 | 44 |
| v2 | 5/6 | 1 | 3 | 0/10 | 18 | 23 |
| v3 | 4/6 | 1 | 2 | 1/10 | 24 | 30 |
| v4 | 5/6 | 0 | 3 | 0/10 | 26 | 35 |
| v2 + salvaguarda | 5/6 | 4 | 0 | 0/10 | 17 | 23 |

Los sets extra (`preguntas_nuevas.txt`, `preguntas_nuevas2.txt`, con `expected/esperados_nuevas*.txt`) sirven para validar con preguntas no vistas:
```bash
./run_tests.sh prompts/prompt_v2.txt questions/preguntas_nuevas.txt > results/nuevas_v2.txt
python3 score.py expected/esperados_nuevas.txt results/nuevas_v2.txt
```
(No hay valores de referencia guardados para estos sets; genera los tuyos.)

## 6. Limitaciones a tener presentes
- Comparación numérica débil (Q3: "2 meses" vs mínimo de 3).
- "Hola" provoca que vuelque los documentos.
- Muestra pequeña (10 preguntas), una corrida, temperatura 0.1.
- Documentos pegados en el prompt (no RAG): no escala a cientos de políticas; siguiente paso natural: RAG/Llama Stack y un modelo más grande con GPU.
- Latencia ~2 tok/s en CPU: apto para demo, no para producción.
