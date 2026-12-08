#!/usr/bin/env bash
# Instala el operador de OpenShift AI y espera a que el CSV quede en Succeeded.
set -euo pipefail
DIR="$(cd "$(dirname "$0")/.." && pwd)"
oc whoami >/dev/null || { echo "Haz oc login primero"; exit 1; }
oc apply -f "$DIR/manifests/00-namespace-operator.yaml"
echo "Esperando CSV rhods-operator (max 10 min)..."
for i in $(seq 1 60); do
  phase=$(oc get csv -n redhat-ods-operator -o jsonpath='{.items[?(@.spec.displayName=="Red Hat OpenShift AI")].status.phase}' 2>/dev/null || true)
  [ -z "$phase" ] && phase=$(oc get csv -n redhat-ods-operator -o jsonpath='{.items[0].status.phase}' 2>/dev/null || true)
  echo "  [$i] fase: ${phase:-pendiente}"
  [ "$phase" = "Succeeded" ] && exit 0
  sleep 10
done
echo "Timeout esperando al operador"; exit 1
