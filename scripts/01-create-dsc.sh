#!/usr/bin/env bash
# Crea el DataScienceCluster y espera a que el dashboard este disponible.
set -euo pipefail
DIR="$(cd "$(dirname "$0")/.." && pwd)"
oc apply -f "$DIR/manifests/01-datasciencecluster.yaml"
echo "Esperando DSC Ready (max 15 min)..."
for i in $(seq 1 90); do
  ph=$(oc get dsc default-dsc -o jsonpath='{.status.phase}' 2>/dev/null || true)
  echo "  [$i] DSC: ${ph:-pendiente}"
  [ "$ph" = "Ready" ] && break
  sleep 10
done
oc apply -f "$DIR/manifests/02-hardwareprofile-cpu-large.yaml"
oc apply -f "$DIR/manifests/03-project.yaml"
echo "Dashboard:"
oc get route -n redhat-ods-applications -o jsonpath='{range .items[*]}https://{.spec.host}{"\n"}{end}'
