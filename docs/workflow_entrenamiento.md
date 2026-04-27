# Workflow de Entrenamiento — Flyff FWC Bot

## Herramientas requeridas

```bash
# Python 3.11+
pip install mss pynput pillow numpy torch torchvision
pip install easyocr flask flask-cors ultralytics

# O con el requirements.txt del repo BOT-MMORPG-AI:
cd BOT-MMORPG-AI
pip install -r versions/0.01/requirements.txt
```

---

## FASE 1 — Grabar gameplay (recorder propio)

```bash
cd flyff-python-server/recorder
python record.py
```

**Qué hace:**
- Captura pantalla a 5 FPS → `training_data/images/SESION/000001.jpg`
- Registra mouse (posición + clics) y teclado → `training_data/inputs_SESION.json`
- ESC para detener

**Recomendaciones para una buena sesión:**
- Mínimo 30 minutos de farmeo activo
- Incluir: atacar mobs normales, evitar mobs peligrosos (nombre rojo), usar skills, recolectar drops
- NO incluir: menús, inventario abierto, AFK, chat
- Resolución fija — no cambiar tamaño de ventana durante la sesión

---

## FASE 2 — Usar BOT-MMORPG-AI para entrenamiento

El repo `BOT-MMORPG-AI` tiene su propio grabador. Puedes usarlo directamente:

```bash
cd C:\Users\SIEMENS\Documents\flyff_fwc_bot\BOT-MMORPG-AI\versions\0.01

# 1. Grabar con el sistema de BOT-MMORPG-AI:
python 1-collect_data.py
# → Graba pantalla + inputs como arrays .npy sincronizados

# 2. Entrenar:
python 2-train_model.py
# → Configura: model=efficientnet_lstm, epochs=50
# → Output: models/flyff_fwc_model.pth

# 3. Ejecutar bot:
python 3-test_model.py
```

---

## FASE 3 — Crear perfil de Flyff FWC

Copiar `game_profiles/flyff_fwc.yaml` (de este repo) a:
```
BOT-MMORPG-AI/game_profiles/flyff_fwc.yaml
```

---

## FASE 4 — Integrar con Chrome Extension

Una vez el modelo esté entrenado, la Chrome Extension puede:
1. Enviar screenshot del canvas a `localhost:5000/analyze`
2. Recibir: `{ name: "Young Lawolf", type: "normal", safe: true }`
3. Decidir atacar o skip

```javascript
// En flyff.ts (Chrome Extension):
const response = await fetch('http://localhost:5000/analyze', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ screenshot: canvasBase64 })
});
const { name, type, safe } = await response.json();
```

---

## Tiempos estimados

| Tarea | Tiempo estimado |
|---|---|
| Grabar 1h de gameplay | 1 hora real |
| Entrenar (GPU) | 30-60 min |
| Entrenar (CPU) | 2-4 horas |
| Integrar con Extension | 1 sesión de desarrollo |

---

## Videos de referencia

- [PyAutoGUI Bot Tutorial 1/4](https://www.youtube.com/watch?v=c07esP_ThBA)
- [Completed MMO Bot 4/4](https://www.youtube.com/watch?v=iA95DvehUoM)
- [Game Automation with YOLOv8](https://www.youtube.com/watch?v=PDzifxuEric)
- [OpenCV Object Detection in Games](https://www.youtube.com/watch?v=FylRUEEWhCo)
