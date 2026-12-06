"""Genera sbom.json (formato CycloneDX simplificado) desde el entorno actual:
lista cada paquete instalado con su versión. Se corre dentro del venv del
proyecto:  python generar_sbom.py
"""
import json
import subprocess
import sys

salida = subprocess.run([sys.executable, "-m", "pip", "list", "--format=json"],
                        capture_output=True, text=True, check=True)
componentes = [{"type": "library", "name": p["name"], "version": p["version"]}
               for p in json.loads(salida.stdout)]
sbom = {"bomFormat": "CycloneDX", "specVersion": "1.5", "version": 1,
        "metadata": {"component": {"type": "application",
                                   "name": "agente-local-genvita-p5"}},
        "components": componentes}
with open("sbom.json", "w", encoding="utf-8") as f:
    json.dump(sbom, f, indent=2, ensure_ascii=False)
print(f"sbom.json generado con {len(componentes)} componentes.")
