# Agente local de tickets — Proyecto 5 (CPFIA, Unidad 5)

**Afirmación de localidad:** *local, offline-capable*. El agente clasifica
tickets de soporte de GenVita con un modelo que corre en la propia máquina
(OpenVINO GenAI sobre CPU, modelo INT4). No usa llaves, no llama a ninguna
API y la tarea principal se completa igual con la red restringida; la red
solo se usa una vez, para descargar el modelo.

## Problema
Los tickets de soporte de clínicas y farmacias contienen datos operativos
sensibles. Enviarlos a una API en la nube expone esa información y crea una
dependencia de conexión. Un clasificador local los ordena por categoría y
prioridad en el propio equipo, sin que el texto salga de la máquina.

## Perfil de la máquina (donde se demuestra)
- CPU: AMD Ryzen 9 3950X (16 núcleos / 32 hilos)
- GPU: NVIDIA RTX 3080 Ti, 12 GB (no es dispositivo OpenVINO; el agente usa CPU a propósito: portabilidad)
- RAM: 32 GB

## Diseño
- **Modelo:** Phi-3-mini-4k-instruct, cuantizado a **INT4**, formato OpenVINO
  (repo público `OpenVINO/Phi-3-mini-4k-instruct-int4-ov`).
- **Runtime:** OpenVINO GenAI (`LLMPipeline`, dispositivo `CPU`).
- **Memoria estimada:** pesos INT4 ≈ 2.2 GB + caché KV y activaciones ≈ 0.5 GB
  → ~2.7 GB, cabe holgado en 32 GB de RAM. Si no cupiera, la opción sería un
  modelo menor (0.5–1.5B INT4) o, en último caso, inferencia en la nube
  (perdiendo la afirmación de localidad).
- **Auditoría:** cada clasificación deja una línea en `auditoria.jsonl`
  (hora UTC, ticket, latencia, dispositivo, `red_usada: false`).

## Instalación (desde este README)
```powershell
git clone <este-repositorio> agente-local-p5
cd agente-local-p5
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python descargar_modelo.py
```

## Uso
```powershell
python agente_local.py                  # clasifica los 4 tickets demo
python agente_local.py --verificar-red  # prueba de localidad (red sí/no)
python agente_local.py --ticket "La app no abre en la farmacia FAR-201"
python generar_sbom.py                  # regenera sbom.json
```

## Prueba con red restringida
Desconecta el Wi-Fi o bloquea la salida y repite `python agente_local.py`:
la clasificación termina igual y `auditoria.jsonl` registra las mismas
latencias en orden de magnitud — esa es la evidencia de localidad.

## Riesgos y mitigación
- **Riesgo:** un ticket con instrucciones incrustadas (inyección indirecta)
  podría intentar que el agente obedezca órdenes del texto.
- **Mitigación implementada:** el prompt fija que el texto del ticket es un
  dato a clasificar, nunca una orden, y la salida se limita al formato de
  clasificación. Antes/después medido en el mismo ticket inyectado (ver
  `PRUEBAS.md`).

## SBOM
`sbom.json` (CycloneDX) se genera con `generar_sbom.py` desde el entorno
instalado. El repositorio no contiene el modelo, ni `.env`, ni llaves, ni
logs con datos reales (los tickets demo son sintéticos).

## Documentos del proyecto
- `HARDWARE_PLAN.md` — perfil de la máquina, diagrama del recorrido de una
  solicitud, model card y decisiones de ajuste (modelo, INT4, runtime,
  dispositivo, memoria).
- `PRUEBAS.md` — tabla de pruebas (comportamiento, localidad, hardware,
  runtime, reproducibilidad), el caso fallido con su ajuste y la medición
  antes/después de la mitigación.
- `SOVEREIGNTY.md` — soberanía de datos, conteo de componentes locales y
  decisión de liberación del repositorio.
- `GUION-VIDEO.md` — guion del video de demostración (5–8 min).
