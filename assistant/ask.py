#!/usr/bin/env python3
"""Cliente de streaming para el modelo servido con vLLM (API compatible con OpenAI).

Uso:  python3 ask.py prompts/prompt_v2.txt "¿Cuántos días de vacaciones tengo?"
Variables de entorno: URL (https://<ruta>), TOKEN (token del ServiceAccount)
Opcionales: MODEL (default granite-3-1-2b-instruct), DOCS (default docs.md), MAX_TOKENS (120)
"""
import json, os, sys, time, ssl, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))


def build_messages(prompt_file, question, docs_file=None):
    docs_file = docs_file or os.environ.get("DOCS", os.path.join(HERE, "docs.md"))
    with open(prompt_file, encoding="utf-8") as f:
        prompt = f.read().strip()
    with open(docs_file, encoding="utf-8") as f:
        docs = f.read().strip()
    # El orden importa: prompt + documentos primero (prefijo cacheable), pregunta al final.
    return [{"role": "system", "content": prompt + "\n\n" + docs},
            {"role": "user", "content": question}]


def stream_answer(prompt_file, question, echo=True):
    url = os.environ["URL"].rstrip("/") + "/v1/chat/completions"
    token = os.environ.get("TOKEN", "")
    body = {
        "model": os.environ.get("MODEL", "granite-3-1-2b-instruct"),
        "messages": build_messages(prompt_file, question),
        "temperature": 0.1,
        "max_tokens": int(os.environ.get("MAX_TOKENS", "120")),
        "stream": True,
    }
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json",
                                          "Authorization": "Bearer " + token})
    ctx = ssl.create_default_context()
    if os.environ.get("INSECURE") == "1":  # clusters de laboratorio con CA propia
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
    t0 = time.time(); first = None; text = ""
    with urllib.request.urlopen(req, context=ctx, timeout=600) as r:
        for raw in r:
            line = raw.decode("utf-8", "ignore").strip()
            if not line.startswith("data:"):
                continue
            data = line[5:].strip()
            if data == "[DONE]":
                break
            try:
                delta = json.loads(data)["choices"][0]["delta"].get("content") or ""
            except (KeyError, IndexError, ValueError):
                continue
            if delta and first is None:
                first = time.time() - t0
            text += delta
            if echo:
                sys.stdout.write(delta); sys.stdout.flush()
    return text, (first or 0.0), time.time() - t0


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    text, first, total = stream_answer(sys.argv[1], " ".join(sys.argv[2:]))
    print("\n[primer token: %.1fs | total: %.1fs]" % (first, total))


if __name__ == "__main__":
    main()
