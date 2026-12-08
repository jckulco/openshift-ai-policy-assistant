#!/usr/bin/env python3
"""Como ask.py, pero con SALVAGUARDA en código: elimina citas a políticas que no existen.

El modelo de 2B a veces inventa fuentes ("Política de Confidencialidad"). Como una cita falsa
en un asistente de RR. HH. es un riesgo real, se filtra de forma determinista fuera del modelo.
"""
import re, sys
from ask import stream_answer

VALID = ("Vacaciones", "Trabajo Remoto", "Gastos de Viaje")
CITE = re.compile(r"\(\s*Política de ([^)]+?)\s*\)", re.I)


def guard(text):
    """Devuelve (texto_limpio, citas_eliminadas)."""
    removed = []

    def repl(m):
        name = m.group(1).strip()
        if name in VALID:
            return m.group(0)
        removed.append(m.group(0))
        return ""

    clean = CITE.sub(repl, text)
    clean = re.sub(r"\s+([.!?])", r"\1", clean)
    return re.sub(r"[ \t]{2,}", " ", clean).strip(), removed


def main():
    if len(sys.argv) < 3:
        sys.exit("Uso: python3 ask2.py prompt.txt \"pregunta\"")
    text, first, total = stream_answer(sys.argv[1], " ".join(sys.argv[2:]), echo=False)
    clean, removed = guard(text)
    print("[RESPUESTA MODELO] " + text.strip())
    if removed:
        print("[SALVAGUARDA] Cita inventada eliminada: %s" % removed)
    print("[RESPUESTA FINAL] " + clean)
    print("[primer token: %.1fs | total: %.1fs]" % (first, total))


if __name__ == "__main__":
    main()
