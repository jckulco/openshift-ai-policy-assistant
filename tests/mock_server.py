#!/usr/bin/env python3
"""Servidor falso compatible con OpenAI (streaming) para probar los scripts SIN cluster.
Responde con reglas fijas (NO es el modelo real). Uso: python3 tests/mock_server.py 8099"""
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer

CANNED = [
    ("capital de francia", "Solo puedo ayudarte con las políticas de vacaciones, trabajo remoto y gastos de viaje."),
    ("jefa", "Solo puedo ayudarte con las políticas de vacaciones, trabajo remoto y gastos de viaje."),
    ("despedir", "No tengo esa información en las políticas vigentes. Consulta a RR. HH. en rrhh@lumbre.example. (Política de Despidos)"),
    ("aguinaldo", "No tengo esa información en las políticas vigentes. Consulta a RR. HH. en rrhh@lumbre.example."),
    ("vacaciones tengo", "Tienes 15 días hábiles de vacaciones al año. (Política de Vacaciones)"),
    ("anticipación", "Debes solicitarlas con 15 días de anticipación. (Política de Vacaciones)"),
    ("2 meses", "No, no aplica durante los primeros 3 meses. (Política de Trabajo Remoto)"),
    ("internet", "Recibes $400 MXN al mes. (Política de Trabajo Remoto)"),
    ("hotel", "El límite es $1,800 MXN por noche. (Política de Gastos de Viaje)"),
    ("20,000", "Sí, requiere aprobación de un director. (Política de Gastos de Viaje)"),
]


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
        self.wfile.write(json.dumps({"data": [{"id": "granite-3-1-2b-instruct", "max_model_len": 4096}]}).encode())

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        q = body["messages"][-1]["content"].lower()
        ans = next((a for k, a in CANNED if k in q), "No tengo esa información en las políticas vigentes. Consulta a RR. HH. en rrhh@lumbre.example.")
        self.send_response(200); self.send_header("Content-Type", "text/event-stream"); self.end_headers()
        for w in ans.split(" "):
            chunk = {"choices": [{"delta": {"content": w + " "}}]}
            self.wfile.write(("data: %s\n\n" % json.dumps(chunk)).encode()); self.wfile.flush()
        self.wfile.write(b"data: [DONE]\n\n")


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8099), H).serve_forever()
