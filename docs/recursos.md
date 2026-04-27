# Recursos — Estado del Arte

## Repos de referencia

| Repo | Descripción |
|---|---|
| [BOT-MMORPG-AI](https://github.com/ruslanmv/BOT-MMORPG-AI) | Framework principal — Imitation Learning para MMORPGs |
| [ai-gameplay-bot](https://github.com/ruslanmv/ai-gameplay-bot) | Aprende de videos de YouTube/Twitch |
| [flyff-bots](https://github.com/xandao-dev/flyff-bots) | Bots específicos de Flyff (AHK) |
| [flyff_combat_bot](https://github.com/vektorprime/flyff_combat_bot) | Bot de combate para Flyff Universe |

## Videos YouTube

| Video | Canal | Relevancia |
|---|---|---|
| [PyAutoGUI Bot Tutorial 1/4](https://www.youtube.com/watch?v=c07esP_ThBA) | LearnCodeByGaming | Setup inicial |
| [Completed MMO Bot 4/4](https://www.youtube.com/watch?v=iA95DvehUoM) | LearnCodeByGaming | Bot completo con imagen |
| [OpenCV Object Detection in Games](https://www.youtube.com/watch?v=FylRUEEWhCo) | LearnCodeByGaming | Detección con OpenCV |
| [Game Automation with YOLOv8](https://www.youtube.com/watch?v=PDzifxuEric) | — | YOLOv8 + automatización |
| [Python Game Bot intro](https://www.youtube.com/watch?v=01od80SMG3s) | — | Introducción general |

## Herramientas clave

| Herramienta | Para qué | Docs |
|---|---|---|
| `mss` | Captura pantalla rápida (30+ FPS) | https://python-mss.readthedocs.io |
| `pynput` | Mouse + teclado listener/controller | https://pynput.readthedocs.io |
| `pyautogui` | Control de mouse/teclado | https://pyautogui.readthedocs.io |
| `EasyOCR` | OCR pre-entrenado, sin setup | https://github.com/JaidedAI/EasyOCR |
| `ultralytics` | YOLOv8 — detección de objetos | https://docs.ultralytics.com |
| `torch` | PyTorch — entrenamiento ML | https://pytorch.org |

## Arquitectura recomendada — EfficientNet-LSTM

```
Input: frame 640x480 RGB
    ↓
EfficientNet-B0 (backbone)
    ↓ feature vector 1280-dim
LSTM (512 hidden, 2 layers)
    ↓ temporal context
Multi-head output:
    ├── mouse_x, mouse_y (regression)
    ├── left_click (binary)
    └── keys: z, tab, f1..f4 (multi-label)
```

**Performance:** >30 FPS GPU / >5 FPS CPU

## Papers relevantes

- [General Video Game AI: Learning from Screen Capture](https://arxiv.org/pdf/1704.06945) — DQN desde pantalla
- [Human-AI Collaborative Bot Detection in MMORPGs](https://arxiv.org/html/2508.20578v1) — detección de bots (útil para evasión)
