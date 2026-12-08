# 04 · Desplegar Granite 3.1 2B Instruct (ruta principal: dashboard)

## Datos del modelo
- URI: `hf://ibm-granite/granite-3.1-2b-instruct` (≈4.72 GiB, pública; no requiere token de HF).
- Se evaluaron variantes cuantizadas (w4a16, Phi-4-mini AMD), pero se eligió Granite 2B sin cuantizar por simplicidad y compatibilidad con el runtime vLLM CPU x86 (sin GPU, solo AVX2).

## Pasos en el dashboard
1. *AI hub / Models → Model deployments* (o *Projects → asistente-de-politicas → Deployments*) → **Deploy model**.
2. **Model location:** *URI – v1* → URI `hf://ibm-granite/granite-3.1-2b-instruct`, tipo *Generative AI model (e.g. LLM)*.
3. **Model deployment name:** `granite-3.1-2b-instruct` (el recurso queda `granite-3-1-2b-instruct`).
4. **Hardware profile:** `cpu-large` (8 CPU / 16 GiB, request=limit).
5. **Serving runtime:** plantilla *vLLM CPU (x86)* (v0.24.0 en la versión original; imagen `registry.redhat.io/rhaii/vllm-cpu-rhel9@sha256:...`).
6. **Advanced settings:**
   - Marca **Make model deployment available through an external route**.
   - Marca **Require token authentication**; Service account name: `granite-3-1-2b-instruct-sa`.
   - Replicas: 1.
7. **Argumentos del runtime** (agrega a los predefinidos): `--max-model-len=4096`
   **Variables de entorno:** `VLLM_CPU_KVCACHE_SPACE=2`
8. Deploy.

## Si quedó con 8 GiB (OOMKilled) o escalado a 0
```bash
./scripts/02-patch-resources.sh
```
## Seguimiento
```bash
oc get pods -n asistente-de-politicas -w
oc logs -n asistente-de-politicas deploy/granite-3-1-2b-instruct-predictor -c kserve-container -f
```
- Descarga del modelo (storage-initializer) y carga: varios minutos. **Calentamiento (warm-up) real: 4–6 min** hasta que responde. Espera `READY` en `oc get inferenceservice`.
- Para ver logs de un contenedor caído: usa `-c kserve-container --previous` (no uses `--all-containers` con `--previous`).

## Ruta alternativa por YAML
`manifests/04-model-serving.yaml` es una referencia. Reemplaza la imagen por la de la plantilla de **tu** cluster:
```bash
oc get template -n redhat-ods-applications -o yaml | grep -B2 -A6 -i 'vllm-cpu'
```
