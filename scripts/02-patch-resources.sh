#!/usr/bin/env bash
# Parche post-despliegue (si desplegaste con el wizard y quedo con 8 GiB / OOMKilled)
set -euo pipefail
NS="${NS:-asistente-de-politicas}"; IS="${IS:-granite-3-1-2b-instruct}"
oc patch inferenceservice "$IS" -n "$NS" --type=merge -p '{"metadata":{"annotations":{"opendatahub.io/hardware-profile-name":"cpu-large","opendatahub.io/hardware-profile-namespace":"redhat-ods-applications"}},"spec":{"predictor":{"model":{"resources":{"requests":{"cpu":"8","memory":"16Gi"},"limits":{"cpu":"8","memory":"16Gi"}}}}}}'
# Si alguien lo escalo a 0 manualmente:
oc scale deployment "${IS}-predictor" -n "$NS" --replicas=1 2>/dev/null || true
echo "Listo. Vigila: oc get pods -n $NS -w"
