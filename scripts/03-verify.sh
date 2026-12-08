#!/usr/bin/env bash
# Verifica el estado de todo el ambiente.
NS="${NS:-asistente-de-politicas}"
echo "== Operador =="; oc get csv -n redhat-ods-operator
echo "== DSC =="; oc get dsc
echo "== Pods en $NS =="; oc get pods -n "$NS"
echo "== InferenceService =="; oc get inferenceservice -n "$NS"
echo "== Uso =="; oc adm top pods -n "$NS" 2>/dev/null || true
