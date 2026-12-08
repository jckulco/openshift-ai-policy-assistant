# 01 · Requisitos y solicitud del cluster

## Cluster IBM TechZone
- Producto: **OpenShift Cluster (VMware on IBM Cloud)** o equivalente, versión **4.21.x**. El operador *Red Hat OpenShift AI* aparece en *Software Catalog* de la consola.
- Topología usada: 3 masters + **3 workers de 16 vCPU x 64 GB** (≈58 GiB y 15.5 CPU asignables por worker). **Sin GPU**: se sirve el modelo en CPU.
- Pide una reserva de al menos unas 24 h; el calentamiento y la evaluación toman horas. Si la reserva expira se pierde todo (por eso este repo).
- Acceso: bastión con `oc` ya instalado; haz `oc login` con el token de la consola (menú de usuario → *Copy login command*).

## Herramientas en el bastión
`oc`, `python3` (≥3.8, solo librería estándar), `curl`, `git`.

## Clonar este repo en el bastión
```bash
git clone <TU_URL_DEL_REPO> openshift-ai-policy-assistant
cd openshift-ai-policy-assistant
oc whoami && oc get nodes
```
Debes ver 6 nodos `Ready`.

## CPU
El modelo corre con vLLM CPU x86 (requiere AVX2; el EPYC 7642 lo tiene). Verifica: `oc debug node/<worker> -- chroot /host lscpu | grep -i avx2`.
