# Context IA — mmorpg_flyff (Python ML Server)
> Leer PRIMERO al iniciar sesión. Contexto completo del proyecto.

---

## Identidad del proyecto

| Campo | Valor |
|---|---|
| Repo | https://github.com/dnetkaizen/mmorpg_flyff.git |
| Ruta local | `C:\Users\SIEMENS\Documents\flyff_fwc_bot\flyff-python-server\` |
| Juego | Flyff Universe FWC — https://universe.flyff.com/play |
| Objetivo | Bot que juega solo usando Imitation Learning |
| Approach | BOT-MMORPG-AI (ruslanmv) adaptado para Flyff |

**Repo companion (Chrome Extension):**
https://github.com/dnetkaizen/flyff_helper_dnk.git
Ruta: `C:\Users\SIEMENS\Documents\flyff_fwc_bot\flyff-universe-helper\`

---

## Por qué este approach (Imitation Learning)

Flyff FWC tiene miles de tipos de mobs. Clasificar cada uno es inviable.
Imitation Learning resuelve esto: **no necesita clasificar mobs** — aprende TU comportamiento de farmeo completo (movimiento, ataque, evasión de peligros) observando cómo juegas.

**Arquitectura recomendada:** EfficientNet-LSTM
- EfficientNet → entiende qué hay en pantalla frame por frame
- LSTM → recuerda la secuencia temporal de acciones
- Resultado: >30 FPS en GPU, >5 FPS en CPU

**Referencia:** https://github.com/ruslanmv/BOT-MMORPG-AI

---

## Flujo completo

```
FASE 1 — Grabar (ya listo)
    python recorder/record.py
    → Jugar Flyff 1-2 horas evitando mobs peligrosos
    → Genera frames JPG + JSON de inputs
    → Guardar en training_data/

FASE 2 — Preparar datos para BOT-MMORPG-AI
    Copiar frames → BOT-MMORPG-AI/versions/0.01/data/
    Usar: 1-collect_data.py del repo clonado

FASE 3 — Entrenar
    cd BOT-MMORPG-AI/versions/0.01/
    python 2-train_model.py
    → 30-60 min GPU / 2-4h CPU
    → Genera modelo .pth en models/

FASE 4 — Ejecutar bot
    python 3-test_model.py
    → Bot juega solo replicando tu estilo

FASE 5 (futuro) — API Flask
    api/app.py ya está listo para usar EasyOCR
    La Chrome Extension puede consultarlo en localhost:5000
```

---

## Estado actual

| Componente | Estado |
|---|---|
| Flask API + EasyOCR | ✅ Implementado — falta probar |
| recorder/record.py | ✅ Implementado — listo para usar |
| game_profiles/flyff_fwc.yaml | ✅ Creado |
| BOT-MMORPG-AI clonado | ✅ En `C:\Users\SIEMENS\Documents\flyff_fwc_bot\BOT-MMORPG-AI\` |
| Training data | ❌ Pendiente — grabar gameplay |
| Modelo entrenado | ❌ Pendiente — necesita training data |

---

## Archivos clave

| Archivo | Propósito |
|---|---|
| `api/app.py` | Flask endpoints `/health` y `/analyze` |
| `api/analyzer.py` | EasyOCR + color detection + clasificación |
| `recorder/record.py` | Graba pantalla + mouse + teclado |
| `game_profiles/flyff_fwc.yaml` | Config de Flyff para BOT-MMORPG-AI |
| `docs/workflow_entrenamiento.md` | Paso a paso del entrenamiento |
| `docs/investigacion.md` | Todo lo investigado y descartado |

---

## BOT-MMORPG-AI — ubicación local

```
C:\Users\SIEMENS\Documents\flyff_fwc_bot\BOT-MMORPG-AI\
├── versions/0.01/
│   ├── 1-collect_data.py   ← grabar datos
│   ├── 2-train_model.py    ← entrenar
│   └── 3-test_model.py     ← ejecutar bot
├── game_profiles/          ← perfiles de juego (YAML)
├── src/bot_mmorpg/         ← código principal
└── launcher/               ← GUI opcional
```

---

## Checklist al iniciar sesión

- [ ] Verificar que Flask corre: `cd api && python app.py`
- [ ] Verificar recorder: `cd recorder && python record.py` (ESC para salir)
- [ ] Si hay training data nueva → pasar por BOT-MMORPG-AI pipeline
