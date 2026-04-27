# Context IA — BOT-MMORPG-AI (Flyff FWC)
> Leer PRIMERO al iniciar sesión. Contexto completo del proyecto.

---

## Identidad del proyecto

| Campo | Valor |
|---|---|
| Repo base | https://github.com/ruslanmv/BOT-MMORPG-AI |
| Ruta local | `C:\Users\SIEMENS\Documents\flyff_fwc_bot\BOT-MMORPG-AI\` |
| Juego objetivo | Flyff Universe FWC — https://universe.flyff.com/play |
| Objetivo | Framework de Imitation Learning para que la IA juegue Flyff |
| Rama de trabajo (Claude) | `opusnk` |

---

## Ecosistema de 3 proyectos

| Proyecto | Ruta | Rol |
|---|---|---|
| **BOT-MMORPG-AI** (este repo) | `flyff_fwc_bot/BOT-MMORPG-AI/` | Framework AI — colectar datos, entrenar, ejecutar bot |
| **flyff-python-server** | `flyff_fwc_bot/flyff-python-server/` | Grabador de gameplay + Flask API EasyOCR |
| **flyff-universe-helper** | `flyff_fwc_bot/flyff-universe-helper/` | Chrome Extension — automatización en browser |

---

## Python / Entorno

| Campo | Valor |
|---|---|
| Gestor | Miniconda3 |
| Ruta base | `C:\Users\SIEMENS\miniconda3\python.exe` — Python 3.13.11 |
| Env ML | `C:\Users\SIEMENS\miniconda3\envs\ml\python.exe` |
| Env recomendado | `ml` (para ML/torch) o crear venv propio en este repo |

**Activar env ml:**
```bash
conda activate ml
```

**O crear venv propio:**
```bash
C:\Users\SIEMENS\miniconda3\python.exe -m venv .venv
.venv\Scripts\activate
pip install -r versions/0.01/requirements.txt
```

---

## Scripts clave (`versions/0.01/`)

| Script | Comando | Qué hace |
|---|---|---|
| `1-collect_data.py` | `make collect-data` | Graba pantalla + inputs → arrays `.npy` |
| `2-train_model.py` | `make train-model` | Entrena EfficientNet-LSTM → modelo `.pth` |
| `3-test_model.py` | `make test-model` | Ejecuta bot autónomo con modelo entrenado |

**Alternativa sin make:**
```bash
python versions/0.01/1-collect_data.py
python versions/0.01/2-train_model.py
python versions/0.01/3-test_model.py
```

---

## Flujo completo para Flyff

```
FASE 1 — Grabar gameplay (PENDIENTE)
    → Usar flyff-python-server/recorder/record.py (graba frames JPG + JSON)
    → O usar 1-collect_data.py de este repo (graba arrays .npy)
    → Mínimo 30 min de farmeo activo

FASE 2 — Entrenar
    python versions/0.01/2-train_model.py
    → GPU: 30-60 min | CPU: 2-4h

FASE 3 — Bot juega solo
    python versions/0.01/3-test_model.py
    → T para pausar | ESC para detener

FASE 4 — (Opcional) Integrar con Chrome Extension
    La extension consulta Flask API en localhost:5000
    para clasificar mobs antes de atacar
```

---

## Estado actual

| Componente | Estado |
|---|---|
| Scripts collect/train/test | ✅ Disponibles en `versions/0.01/` |
| game_profiles/flyff_fwc.yaml | ✅ Copiado desde flyff-python-server |
| Python / Miniconda | ✅ `C:\Users\SIEMENS\miniconda3\` |
| Env `ml` | ✅ Existe — verificar paquetes antes de usar |
| Training data | ❌ PENDIENTE — grabar gameplay primero |
| Modelo entrenado | ❌ PENDIENTE — necesita training data |

---

## Ramas

| Rama | Propósito |
|---|---|
| `master` | Base del repo original (ruslanmv) — no tocar |
| `opusnk` | Rama de Claude — aquí se trabaja |

---

## Checklist al iniciar sesión

- [ ] Verificar Python: `C:\Users\SIEMENS\miniconda3\python.exe --version`
- [ ] Verificar env ml: `conda activate ml`
- [ ] Verificar que hay training data en `versions/0.01/data/` antes de entrenar
- [ ] Si hay modelo `.pth` en `versions/0.01/models/` → listo para correr bot
