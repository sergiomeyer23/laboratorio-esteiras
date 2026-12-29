"""Filtro de nomes pessoais. Guarda só resumos SHA-256 dos termos, nunca o texto."""
import hashlib, re, unicodedata

_BLOQUEADOS = {
    "36033babfb48ec64e197c97fb40d65e6c79f81e04c61aeccef3009e01645ab8d",
    "d4a83e68937b72940d9ac63bf86cb9db9710087dba05f406feafe598e1eae7d5",
}
_cache = {}

def _h(s):
    return hashlib.sha256(s.encode()).hexdigest() in _BLOQUEADOS

def _bloqueado(tok):
    if tok in _cache:
        return _cache[tok]
    n = "".join(c for c in unicodedata.normalize("NFD", tok.lower()) if unicodedata.category(c) != "Mn")
    n = n.rstrip("0123456789")
    r = len(n) >= 5 and (_h(n) or (len(n) == 11 and _h(n[:6]) and _h(n[6:])))
    _cache[tok] = r
    return r

def filtrar_nomes(texto):
    return re.sub(r"[^\W_]{5,}", lambda m: "[nome removido]" if _bloqueado(m.group(0)) else m.group(0), texto or "")
