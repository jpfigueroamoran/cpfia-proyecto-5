"""Descarga UNA vez el modelo INT4 en formato OpenVINO (requiere red solo aquí).
Modelo: Phi-3-mini-4k-instruct cuantizado a INT4 por OpenVINO (repo público
de OpenVINO en Hugging Face). Después de la descarga, el agente corre offline.
"""
from huggingface_hub import snapshot_download

if __name__ == "__main__":
    ruta = snapshot_download(
        repo_id="OpenVINO/Phi-3-mini-4k-instruct-int4-ov",
        local_dir="modelo-int4",
    )
    print("Modelo descargado en:", ruta)
