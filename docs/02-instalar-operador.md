# 02 · Instalar el operador de OpenShift AI

## Automático
```bash
./scripts/00-install-operator.sh
```
Aplica `manifests/00-namespace-operator.yaml` (Namespace `redhat-ods-operator`, OperatorGroup, Subscription `rhods-operator`, canal **stable-3.x**, fuente `redhat-operators`) y espera al CSV en `Succeeded`.

## Manual (alternativa por consola)
Consola web → *Ecosystem → Software Catalog* → "Red Hat OpenShift AI" → canal `stable-3.x` → Install (todos los namespaces/valores por defecto).

## Verificación
```bash
oc get csv -n redhat-ods-operator          # rhods-operator.3.5.x  Succeeded
oc get crd | grep -E 'datascienceclusters|dscinitialization'
oc get dsci                                # default-dsci, lo crea el operador
```
Versión usada originalmente: **3.5.2**. Si tu catálogo trae otra 3.x, el flujo es el mismo; revisa `oc explain datasciencecluster.spec.components` si un campo cambió.
