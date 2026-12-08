# 10 · Decisiones de diseño y lecciones aprendidas

| Decisión | Razón | Alternativa descartada |
|---|---|---|
| Granite 3.1 2B Instruct | Pequeño, multilingüe, abierto, cabe en CPU | Modelos mayores (sin GPU, muy lentos); cuantizados (complejidad) |
| vLLM CPU x86 + KServe RawDeployment | Runtime soportado por OpenShift AI, sin Serverless | Knative/Serverless (más componentes) |
| 8 CPU / 16 GiB | Con 8 GiB el pod muere por OOM | Perfil por defecto |
| `--max-model-len=4096` | Cabe prompt+documentos+respuesta y limita KV cache | Contexto mayor (memoria) |
| Documentos pegados en el prompt | Simple, 3 políticas cortas, auditable | RAG (sobreingeniería aquí) |
| Prompt: reglas + docs primero, pregunta al final | Prefix caching (84 s → 13 s) | Pregunta antes de los docs |
| Temperatura 0.1 | Respuestas estables | Temperatura alta |
| Frases fijas de rechazo | Medibles con regex | Rechazos libres |
| Filtro de citas en código | El modelo inventa fuentes; el código es determinista | Confiar solo en el prompt |

## Lecciones
- Medir antes de afirmar: mis primeras predicciones sobre v1/v3 resultaron erróneas; el medidor las corrigió.
- Más prompt no es mejor: v3/v4 no superaron a v2.
- Lo que el modelo pequeño no hace bien (comparar números) se documenta, no se esconde.
- Un solo trabajo de evaluación a la vez; calentar antes de medir.
- Nunca pegues tokens en chats ni los muestres en pantalla.
