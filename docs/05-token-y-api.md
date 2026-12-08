# 05 · Token, URL y prueba de la API

```bash
source scripts/env.sh       # exporta URL y TOKEN (8 h); source, no ./
curl -s -H "Authorization: Bearer $TOKEN" $URL/v1/models | python3 -m json.tool | head
```
Debes ver el modelo `granite-3-1-2b-instruct` con `max_model_len: 4096`.

Prueba de chat:
```bash
curl -s $URL/v1/chat/completions -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' \
 -d '{"model":"granite-3-1-2b-instruct","messages":[{"role":"user","content":"Di hola en una frase"}],"max_tokens":30}'
```
- Si el certificado de la ruta no es de confianza: `export INSECURE=1` (ask.py) o `curl -k`.
- El token expira; si da 401, repite `source scripts/env.sh`. El SA correcto es `granite-3-1-2b-instruct-sa` (no `default`).
- Rendimiento esperado en CPU: ≈13 tok/s de prefill y **≈2 tok/s** de generación. Una respuesta de ~25 palabras tarda 20–35 s. **Calienta el prefijo** antes de medir o hacer la demo (ver docs/06).
- **Prefix caching:** el prompt (reglas + documentos) va primero y la pregunta al final, así el prefijo se reutiliza: 84 s en frío → 13 s en caliente.
