"""Revisa el repositorio antes de cada commit: credenciales escritas en el código y datos personales."""
import re, sys
from pathlib import Path

REGLAS = [
    ("Credencial en el código", re.compile(r"(password|passwd|token|secret|api_key)\s*=\s*['\"][^'\"]{6,}['\"]", re.I)),
    ("Teléfono (dato personal)", re.compile(r"\b(?:\+?52\s?)?\d{2}[\s-]?\d{4}[\s-]?\d{4}\b")),
    ("CURP (dato personal)", re.compile(r"\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b")),
    ("Correo personal", re.compile(r"[\w.+-]+@(gmail|hotmail|outlook|yahoo)\.com", re.I)),
]
IGNORAR = {".git", "salidas", "__pycache__", ".venv"}
EXT = {".py", ".csv", ".md", ".txt", ".ipynb", ".json", ".env"}

raiz = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
hallazgos = []
for f in sorted(raiz.rglob("*")):
    if f.is_dir() or any(p in IGNORAR for p in f.parts) or (f.suffix not in EXT and f.name != ".env"):
        continue
    if f.name in (".env", ".env.example", "revisar_seguridad.py"):
        continue
    for n, linea in enumerate(f.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
        for nombre, regla in REGLAS:
            if regla.search(linea):
                hallazgos.append((f.relative_to(raiz), n, nombre, linea.strip()[:70]))

for f, n, nombre, linea in hallazgos:
    print(f"[HALLAZGO] {f}:{n} -> {nombre}: {linea}")
print(f"Revisión de seguridad: {len(hallazgos)} hallazgo(s).")
sys.exit(1 if hallazgos else 0)
