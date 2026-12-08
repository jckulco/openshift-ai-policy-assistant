# 03 · DataScienceCluster, perfil de hardware y proyecto

```bash
./scripts/01-create-dsc.sh
```
Crea:
1. **DataScienceCluster `default-dsc`** (`v2`) con solo `dashboard`, `workbenches`, `kserve` y `ogx` en *Managed*; el resto *Removed* para ahorrar recursos. KServe corre solo en **RawDeployment** (sin Serverless/Knative).
2. **HardwareProfile `cpu-large`** (namespace `redhat-ods-applications`): 8 CPU / 16 GiB por defecto, máximo 12 / 24 GiB. El perfil por defecto (4 CPU / 8 GiB) hace que el pod muera por **OOMKilled**.
3. **Proyecto** `asistente-de-politicas`.

## Verificación
```bash
oc get dsc                       # PHASE Ready
oc get pods -n redhat-ods-applications
oc get route -n redhat-ods-applications   # URL del dashboard (rhods-dashboard)
```
Abre la URL del dashboard e inicia sesión con tu usuario del cluster (con permisos de administrador del cluster). Debe verse la pantalla de OpenShift AI.

> Si un campo del DSC es rechazado por el schema, mira `oc get csv -n redhat-ods-operator -o jsonpath='{.items[0].metadata.annotations.alm-examples}'` para ver el ejemplo vigente.
