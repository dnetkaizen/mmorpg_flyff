# Flyff FWC — Python ML Server (mmorpg_flyff)

Bot de Flyff Universe basado en **Imitation Learning** usando [BOT-MMORPG-AI](https://github.com/ruslanmv/BOT-MMORPG-AI).

## Repos del proyecto

| Repo | Propósito |
|---|---|
| [flyff_helper_dnk](https://github.com/dnetkaizen/flyff_helper_dnk) | Chrome Extension (JS/TS) — radar, debug console |
| [mmorpg_flyff](https://github.com/dnetkaizen/mmorpg_flyff) | **ESTE REPO** — Python ML server |

---

## Arquitectura

```
Chrome Extension (JS)
    │  fetch localhost:5000/analyze
    ▼
Flask API (api/app.py)
    │
    ├── EasyOCR → lee nombre del mob del panel
    ├── Color analysis → clasifica peligro (blanco/amarillo/rojo)
    └── Retorna: { name, type, safe }

Imitation Learning Pipeline:
    recorder/record.py → graba gameplay
    BOT-MMORPG-AI/     → entrena EfficientNet-LSTM
    → bot juega solo
```

---

## Inicio rápido

### Sin Docker (desarrollo)
```bash
cd api
pip install -r requirements.txt
python app.py
# Servidor en http://localhost:5000
```

### Con Docker
```bash
docker compose up --build
```

### Grabar gameplay para entrenamiento
```bash
cd recorder
pip install mss pynput pillow
python record.py
# Juega Flyff normalmente — ESC para detener
```

---

## Flujo completo de entrenamiento

Ver `docs/workflow_entrenamiento.md`

---

## Estructura

```
mmorpg_flyff/
├── api/                    # Flask server + EasyOCR analyzer
│   ├── app.py
│   ├── analyzer.py
│   ├── Dockerfile
│   └── requirements.txt
├── recorder/               # Grabador de gameplay
│   └── record.py
├── game_profiles/          # Config de Flyff para BOT-MMORPG-AI
│   └── flyff_fwc.yaml
├── docs/                   # Documentación completa
│   ├── context_ia.md       # Contexto para IA — LEER PRIMERO
│   ├── workflow_entrenamiento.md
│   ├── investigacion.md
│   └── recursos.md
├── models/                 # Modelos entrenados (en .gitignore)
├── training_data/          # Datos de grabación (en .gitignore)
├── docker-compose.yml
└── .gitignore
```
