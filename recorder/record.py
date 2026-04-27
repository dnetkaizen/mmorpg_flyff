"""
Gameplay recorder — captura pantalla + inputs del mouse/teclado.
Usa para generar training data para EfficientNet-LSTM (BOT-MMORPG-AI approach).

Uso:
    pip install mss pyautogui pynput pillow
    python record.py

Genera archivos en ../training_data/
"""
import time
import json
import os
from datetime import datetime
from pathlib import Path
from threading import Thread

try:
    import mss
    import mss.tools
    from pynput import mouse, keyboard
    from PIL import Image
except ImportError:
    print("Instala: pip install mss pynput pillow")
    exit(1)

OUTPUT_DIR = Path(__file__).parent.parent / 'training_data'
OUTPUT_DIR.mkdir(exist_ok=True)

session_id = datetime.now().strftime('%Y%m%d_%H%M%S')
img_dir    = OUTPUT_DIR / 'images' / session_id
img_dir.mkdir(parents=True, exist_ok=True)

inputs_log = []
frame_count = 0
recording   = True
FPS         = 5  # capturas por segundo


def capture_loop():
    global frame_count
    with mss.mss() as sct:
        monitor = sct.monitors[1]  # pantalla principal
        while recording:
            ts = time.time()
            img = sct.grab(monitor)
            pil = Image.frombytes('RGB', img.size, img.bgra, 'raw', 'BGRX')
            pil = pil.resize((640, 480))  # reducir para entrenamiento
            pil.save(img_dir / f'{frame_count:06d}.jpg', quality=85)
            frame_count += 1
            elapsed = time.time() - ts
            time.sleep(max(0, 1/FPS - elapsed))


def on_click(x, y, button, pressed):
    if pressed:
        inputs_log.append({
            'frame': frame_count,
            'type':  'click',
            'x': x, 'y': y,
            'button': str(button),
            'ts': time.time()
        })


def on_move(x, y):
    inputs_log.append({
        'frame': frame_count,
        'type':  'move',
        'x': x, 'y': y,
        'ts': time.time()
    })


def on_press(key):
    global recording
    try:
        inputs_log.append({'frame': frame_count, 'type': 'key', 'key': key.char, 'ts': time.time()})
    except AttributeError:
        k = str(key)
        if k == 'Key.esc':
            recording = False
            return False
        inputs_log.append({'frame': frame_count, 'type': 'key', 'key': k, 'ts': time.time()})


if __name__ == '__main__':
    print(f'Grabando sesión: {session_id}')
    print(f'Frames → {img_dir}')
    print('Presiona ESC para detener\n')

    cap_thread = Thread(target=capture_loop, daemon=True)
    cap_thread.start()

    mouse_listener    = mouse.Listener(on_click=on_click, on_move=on_move)
    keyboard_listener = keyboard.Listener(on_press=on_press)

    mouse_listener.start()
    keyboard_listener.start()
    keyboard_listener.join()

    recording = False
    cap_thread.join(timeout=2)

    # Guardar inputs
    log_path = OUTPUT_DIR / f'inputs_{session_id}.json'
    with open(log_path, 'w') as f:
        json.dump(inputs_log, f)

    print(f'\nSesión terminada.')
    print(f'  Frames: {frame_count}')
    print(f'  Inputs: {len(inputs_log)}')
    print(f'  Log: {log_path}')
