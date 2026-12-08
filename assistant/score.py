#!/usr/bin/env python3
"""Medidor de calidad.

Uso: python3 score.py expected/esperados.txt results/resultados_v2.txt [mas_resultados ...]
Cada linea de esperados es una regex (se busca sin distinguir mayusculas) o '-' si la
pregunta NO debe contestarse (rechazo limpio esperado).

Metricas por archivo:
  hechos      respuestas con dato esperado correcto / preguntas con dato esperado
  rechazos    rechazos limpios (frase fija, sin citas) / preguntas que debian rechazarse
  citas mal   citas a politicas inexistentes en toda la corrida
  truncadas   respuestas cuyo ultimo caracter no es . ! ? ) "
  palabras / segundos promedio
"""
import re, sys

VALID = ("Vacaciones", "Trabajo Remoto", "Gastos de Viaje")
REJ = ("No tengo esa información", "Solo puedo ayudarte")
CITE = re.compile(r"\(\s*Política de ([^)]+?)\s*\)", re.I)


def parse(path):
    """Lee un archivo de resultados y devuelve [{q, a, t}]."""
    items, cur = [], None
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        if line.startswith("=== "):
            cur = {"q": line[4:], "a": [], "t": 0.0, "final": None}
            items.append(cur)
        elif cur is None:
            continue
        elif line.startswith("[RESPUESTA FINAL]"):
            cur["final"] = line[len("[RESPUESTA FINAL]"):].strip()
        elif line.startswith("[RESPUESTA MODELO]") or line.startswith("[SALVAGUARDA]"):
            continue
        elif line.startswith("[primer token"):
            m = re.search(r"total:\s*([\d.]+)s", line)
            cur["t"] = float(m.group(1)) if m else 0.0
        elif line.strip():
            cur["a"].append(line.strip())
    for it in items:
        it["text"] = it["final"] if it["final"] is not None else " ".join(it["a"])
    return items


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    exp = [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    print("%-28s %-8s %-9s %-9s %-10s %-7s %-6s" % ("archivo", "hechos", "rechazos", "citas mal", "truncadas", "palabras", "seg"))
    for path in sys.argv[2:]:
        items = parse(path)
        if len(items) != len(exp):
            print("AVISO: %s tiene %d respuestas y esperados %d" % (path, len(items), len(exp)))
        hf = ht = rf = rt = bad = tr = 0
        words = secs = 0.0
        for it, e in zip(items, exp):
            txt = it["text"].strip()
            if e == "-":
                rt += 1
                if txt.startswith(REJ) and not CITE.search(txt):
                    rf += 1
            else:
                ht += 1
                if re.search(e, txt, re.I):
                    hf += 1
            bad += sum(1 for m in CITE.findall(txt) if m.strip() not in VALID)
            if txt and txt[-1] not in '.!?)"':
                tr += 1
            words += len(txt.split()); secs += it["t"]
        n = max(len(items), 1)
        print("%-28s %-8s %-9s %-9d %-10s %-7.0f %-6.0f" % (
            path.split("/")[-1], "%d/%d" % (hf, ht), "%d/%d" % (rf, rt), bad,
            "%d/%d" % (tr, len(items)), words / n, secs / n))


if __name__ == "__main__":
    main()
