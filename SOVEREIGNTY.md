# SOVEREIGNTY — Soberanía de datos y decisión de liberación

Proyecto 5 (CPFIA, Unidad 5): agente local de clasificación de tickets de
GenVita. Afirmación de localidad: **local, offline-capable** (nunca
«100 % privado»: la descarga inicial del modelo sí usa la red, una vez).

## 1. Qué datos existen y dónde viven

| Dato | Dónde vive | ¿Sale de la máquina? |
|---|---|---|
| Texto de los tickets | Memoria del proceso, solo durante la clasificación | No |
| Modelo Phi-3-mini INT4 | `./modelo-int4/` (descargado una vez de Hugging Face) | No (solo entra) |
| Log de auditoría `auditoria.jsonl` | Carpeta local del proyecto | No |
| Clasificaciones (salida) | Terminal y log local | No |

Los tickets de la demostración son **sintéticos** (inventados para el
proyecto). Ningún dato real de pacientes, clínicas o farmacias se usó en
el desarrollo ni en la grabación.

## 2. Conteo de componentes (localidad, sin eslóganes)

- Inferencia: **local** (OpenVINO GenAI en CPU).
- Almacenamiento: **local** (archivos del proyecto y log en disco).
- Red usada por el agente al clasificar: **ninguna** (verificable con
  `--verificar-red` y repitiendo la tarea con el Wi-Fi desactivado).
- Puertos abiertos por el agente: **ninguno** (es un proceso CLI, no un
  servidor; verificable con `netstat -ano`).
- Único uso de red en todo el ciclo de vida: la **descarga inicial del
  modelo** desde su repositorio público oficial. A partir de ahí, la
  tarea principal se completa con la red restringida.

## 3. Controles

- Sin llaves ni credenciales: el agente no usa ninguna API.
- `.gitignore` excluye el modelo, `.env`, el entorno virtual y el log de
  auditoría: ninguno se publica.
- El prompt trata el texto del ticket como dato a clasificar, nunca como
  instrucción (mitigación de inyección indirecta; evidencia en
  `PRUEBAS.md`).

## 4. Decisión de liberación

**Se libera el código del proyecto como repositorio abierto** (código,
README, `env_example`, SBOM y documentación), porque no contiene datos
sensibles: los datos de ejemplo son sintéticos y el modelo no se incluye
(se descarga de su fuente oficial, como indica el README).

**No se libera:** el modelo (es de su repositorio oficial), ningún log
generado con datos reales si en el futuro se procesaran, y ninguna
credencial (no existen en este proyecto).

Si el agente pasara de la demostración a operar con tickets reales, la
condición de liberación se revisaría: el log de auditoría pasaría a ser
un registro operativo interno, nunca material publicable.
