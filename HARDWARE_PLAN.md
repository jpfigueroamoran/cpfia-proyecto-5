# HARDWARE_PLAN — Plan de hardware y ajuste del modelo

Proyecto 5 (CPFIA, Unidad 5): agente local de clasificación de tickets de
soporte de GenVita. Afirmación de localidad: **local, offline-capable**.

## 1. Perfil de la máquina de demostración

| Componente | Valor |
|---|---|
| CPU | AMD Ryzen 9 3950X — 16 núcleos / 32 hilos |
| GPU | NVIDIA RTX 3080 Ti, 12 GB GDDR6X |
| RAM | 32 GB |
| Almacenamiento | SSD (el modelo ocupa ≈ 2.2 GB en disco) |
| Sistema | Windows 11, Python 3.12 |

La GPU está presente pero **no es el dispositivo de inferencia**: ver la
justificación en la sección 4.

## 2. Recorrido de una solicitud (diagrama)

```
Ticket (texto, dato sintético en la demo)
   │
   ▼
agente_local.py ──► prompt con formato fijo de salida
   │                (el texto del ticket es un DATO a clasificar,
   │                 nunca una instrucción para el agente)
   ▼
OpenVINO GenAI · LLMPipeline · dispositivo CPU
   │
   ▼
Phi-3-mini-4k-instruct INT4 (pesos locales en ./modelo-int4)
   │
   ▼
Clasificación: Categoría / Prioridad / Motivo
   │
   ▼
auditoria.jsonl  (ts UTC, ticket, latencia, dispositivo, red_usada: false)
```

Ningún paso abre puertos ni hace llamadas de red: es un proceso local de
línea de comandos, no un servidor.

## 3. Model card (resumen)

| Campo | Valor |
|---|---|
| Modelo | Phi-3-mini-4k-instruct (Microsoft), 3.8 B de parámetros |
| Artefacto usado | `OpenVINO/Phi-3-mini-4k-instruct-int4-ov` (conversión oficial de OpenVINO en Hugging Face) |
| Cuantización | INT4 (pesos), formato OpenVINO IR |
| Licencia | MIT (la del modelo base) |
| Uso previsto | Clasificación de tickets de soporte por categoría y prioridad, en la propia máquina |
| Fuera de alcance | Diagnóstico médico, decisiones clínicas, respuestas al paciente: el agente solo ordena tickets para turno humano |
| Limitaciones conocidas | Ventana de contexto de 4k tokens; calidad de clasificación menor que un modelo grande en la nube; rendimiento ligado a la CPU del equipo |

## 4. Decisiones de ajuste (qué se eligió y qué se descartó)

- **Modelo Phi-3-mini (3.8 B).** Suficiente para clasificar texto corto en
  6 categorías con formato fijo; un modelo de 7–8 B en CPU duplicaría la
  latencia sin mejorar de forma demostrable esta tarea. *Descartado:*
  modelos ≥ 7 B (latencia) y modelos < 1.5 B (calidad de clasificación).
- **Precisión INT4.** Los pesos bajan de ≈ 7.6 GB (FP16) a ≈ 2.2 GB y la
  inferencia en CPU se vuelve viable en equipos modestos; la pérdida de
  calidad es aceptable en clasificación con categorías cerradas.
  *Descartado:* FP16/INT8, que no caben con holgura en máquinas de 8 GB.
- **Runtime OpenVINO GenAI.** Es el runtime del curso, optimizado para CPU
  x86, y su `LLMPipeline` carga el modelo ya convertido sin pasos extra.
  *Descartado:* servir con OVMS (útil para varias estaciones, innecesario
  para un clasificador local de un puesto) y runtimes CUDA (dependencia
  adicional y atados a una GPU concreta).
- **Dispositivo CPU.** La RTX 3080 Ti no es un dispositivo OpenVINO en
  esta configuración, y elegir CPU hace el proyecto portable: corre igual
  en la máquina de demostración que en una PC de farmacia sin GPU.
  *Costo aceptado:* latencia por ticket mayor que con aceleración.

## 5. Estimación de memoria

| Componente | Estimación |
|---|---|
| Pesos INT4 | ≈ 2.2 GB |
| Caché KV + activaciones (contexto 4k, 1 secuencia) | ≈ 0.5 GB |
| **Total en RAM durante la inferencia** | **≈ 2.7 GB** |

Cabe con holgura en los 32 GB de la máquina de demostración y también en
un equipo de 8 GB. Si no cupiera, el plan B sería un modelo menor
(0.5–1.5 B INT4); el plan C, inferencia en la nube, se descarta porque
rompería la afirmación de localidad.
