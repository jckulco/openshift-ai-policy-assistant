# Asistente de Políticas de RR. HH. sobre Red Hat OpenShift AI

Laboratorio replicable para levantar **desde cero** Red Hat OpenShift AI sobre un cluster OpenShift (sin GPU), servir un modelo fundacional y construir, evaluar y proteger un asistente sencillo. Puede repetirse cuando se necesite.

**Escenario:** la empresa ficticia *Lumbre Tecnologías* tiene 3 políticas (vacaciones, trabajo remoto, gastos de viaje). Un asistente basado en un modelo fundacional (IBM Granite 3.1 2B Instruct) responde a empleados citando la fuente, rechaza lo que no está documentado y resiste intentos de manipulación.

| Capacidad | Cómo se cubre en el laboratorio |
|---|---|
| Usar un modelo fundacional | Granite 3.1 2B servido con KServe + vLLM CPU en OpenShift AI |
| Diseñar y refinar prompts | Prompts v1→v4 con medición (`assistant/prompts`) |
| Evaluación con prompts de prueba representativos | `score.py`, `run_tests.sh`, `evaluate.sh` |
| Salvaguardas para solicitudes no soportadas | Rechazos fijos en prompt + filtro de citas inventadas en código (`ask2.py`) |

## Ruta rápida
1. Lee `docs/01-requisitos.md` y consigue un cluster (OpenShift 4.21, 3 workers de 16 vCPU x 64 GB).
2. `docs/02` a `docs/05`: instalar operador, DataScienceCluster, desplegar el modelo, obtener token/URL.
3. `docs/06`: ejecutar la evaluación y reproducir las mejoras.
4. `docs/07`: guion opcional para recorrer el laboratorio como una historia. `docs/08`: troubleshooting. `docs/09`: decisiones y lecciones.

## Estructura
```
manifests/   YAML del operador, DSC, HardwareProfile, proyecto, modelo (referencia)
scripts/     00-install-operator, 01-create-dsc, 02-patch-resources, 03-verify, env.sh
assistant/   docs.md, prompts v1-v4, preguntas, esperados, ask.py, ask2.py, score.py, demo.sh...
tests/       servidor simulado y pruebas locales (sin cluster): bash tests/test_all.sh
docs/        guía paso a paso, guion del laboratorio, troubleshooting, decisiones y lecciones
```

## Seguridad
Nunca subas a Git ni muestres en pantalla tokens (`oc login --token`, `$TOKEN`). `.gitignore` ya excluye resultados y tokens.

## Aviso honesto
Los prompts v3/v4 se reconstruyeron a partir de la descripción del laboratorio original; las **métricas de referencia** (docs/06) vienen de las corridas originales, pero **en tu nueva corrida los números variarán** (una sola corrida, modelo pequeño). Usa **tus** propios números.
