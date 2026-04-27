"""
Flyff Universe FWC — Data Collector
Adaptado para farming/auto-leveleo en navegador.
Captura pantalla + teclado + mouse → arrays .npy

Uso:
    cd versions/0.01
    C:\Users\SIEMENS\miniconda3\envs\ml\python.exe flyff_collect_data.py

Controles:
    T     → Pausar/Reanudar grabación
    Q     → Salir
    F8    → Salir (alternativa)
"""

import os
import sys
import time
import signal
from pathlib import Path

import cv2
import numpy as np

# Asegurar imports locales
sys.path.insert(0, str(Path(__file__).resolve().parent))

from grabscreen import grab_screen
from getkeys import key_check

# ============================================================
# Configuración Flyff Universe
# ============================================================

# Región de captura: ventana del navegador (ajustar según tu setup)
# Para fullscreen: (0, 0, 1920, 1080)
# Para ventana: ajustar coordenadas
CAPTURE_REGION = (0, 0, 1920, 1080)

# Resolución de entrada al modelo
MODEL_RESOLUTION = (480, 270)

# Preview
PREVIEW_RESOLUTION = (640, 360)

# Output
OUTPUT_DIR = Path(__file__).resolve().parent / "datasets" / "flyff_fwc"
FILE_PREFIX = "flyff_training_data"

# Cada cuántos samples guardar
SAVE_EVERY = 500
PRINT_EVERY = 100
TARGET_FPS = 20

# ============================================================
# Labels Flyff — acciones de farming
# ============================================================
# 9 movimientos base + 4 skill keys + 1 pick + 1 interact + 1 target + 1 nokey = 17
# Simplificado: one-hot de 9 direcciones + flags de skills

# Direcciones (mismo que original)
W  = [1, 0, 0, 0, 0, 0, 0, 0, 0]
S  = [0, 1, 0, 0, 0, 0, 0, 0, 0]
A  = [0, 0, 1, 0, 0, 0, 0, 0, 0]
D  = [0, 0, 0, 1, 0, 0, 0, 0, 0]
WA = [0, 0, 0, 0, 1, 0, 0, 0, 0]
WD = [0, 0, 0, 0, 0, 1, 0, 0, 0]
SA = [0, 0, 0, 0, 0, 0, 1, 0, 0]
SD = [0, 0, 0, 0, 0, 0, 0, 1, 0]
NK = [0, 0, 0, 0, 0, 0, 0, 0, 1]


def keys_to_output(keys):
    """Convertir teclas presionadas a vector de dirección."""
    if "W" in keys and "A" in keys:
        return WA
    if "W" in keys and "D" in keys:
        return WD
    if "S" in keys and "A" in keys:
        return SA
    if "S" in keys and "D" in keys:
        return SD
    if "W" in keys:
        return W
    if "S" in keys:
        return S
    if "A" in keys:
        return A
    if "D" in keys:
        return D
    return NK


def keys_to_skills(keys):
    """Extraer skills activos como flags binarios: [1,2,3,4,5,F,R,TAB]."""
    skill_keys = ["1", "2", "3", "4", "5", "F", "R", " "]
    return [1 if k in keys else 0 for k in skill_keys]


def next_available_file(output_dir: Path, prefix: str) -> tuple:
    output_dir.mkdir(parents=True, exist_ok=True)
    idx = 1
    while True:
        candidate = output_dir / f"{prefix}-{idx}.npy"
        if not candidate.exists():
            return candidate, idx
        idx += 1


def save_chunk(path: Path, data: list) -> None:
    arr = np.array(data, dtype=object)
    np.save(str(path), arr)
    print(f"[SAVED] {path} ({len(data)} samples)")


def main():
    out_path, idx = next_available_file(OUTPUT_DIR, FILE_PREFIX)

    print("=" * 55)
    print("  FLYFF UNIVERSE FWC — Data Collector")
    print("=" * 55)
    print(f"  Region     : {CAPTURE_REGION}")
    print(f"  Resolution : {MODEL_RESOLUTION}")
    print(f"  FPS target : {TARGET_FPS}")
    print(f"  Output     : {OUTPUT_DIR.resolve()}")
    print(f"  File       : {out_path.name}")
    print("=" * 55)
    print("  T = Pausar | Q = Salir")
    print("=" * 55)

    training_data = []

    # Countdown
    print("Grabación empieza en:")
    for i in range(5, 0, -1):
        print(f"  {i}...")
        time.sleep(1)

    paused = False
    last_toggle_time = 0.0
    running = True

    def _handle_sigint(signum, frame):
        nonlocal running
        running = False

    signal.signal(signal.SIGINT, _handle_sigint)

    print("GRABANDO!!!")

    frame_interval = 1.0 / TARGET_FPS
    last_frame_time = 0.0

    try:
        while running:
            now = time.time()

            # Toggle pausa
            keys_now = key_check()
            if "T" in keys_now and (now - last_toggle_time) > 0.35:
                paused = not paused
                last_toggle_time = now
                print("▶ Reanudado" if not paused else "⏸ Pausado")
                time.sleep(0.1)

            if paused:
                time.sleep(0.05)
                continue

            # FPS limiter
            dt = now - last_frame_time
            if dt < frame_interval:
                time.sleep(max(0.0, frame_interval - dt))
            last_frame_time = time.time()

            # Captura
            screen = grab_screen(region=CAPTURE_REGION)
            if screen is None or screen.size == 0:
                continue

            # Resize + RGB
            screen = cv2.resize(screen, MODEL_RESOLUTION)
            screen = cv2.cvtColor(screen, cv2.COLOR_BGR2RGB)

            # Construir vector de acción: dirección (9) + skills (8) = 17
            direction = keys_to_output(keys_now)
            skills = keys_to_skills(keys_now)
            output = np.array(direction + skills, dtype=np.float32)

            training_data.append([screen, output])

            # Preview
            preview = cv2.resize(screen, PREVIEW_RESOLUTION)
            # BGR para imshow
            cv2.imshow("Flyff Collector", cv2.cvtColor(preview, cv2.COLOR_RGB2BGR))
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

            # Progreso
            if len(training_data) % PRINT_EVERY == 0:
                print(f"  [Info] {len(training_data)} samples")

            # Guardar chunk
            if len(training_data) >= SAVE_EVERY:
                save_chunk(out_path, training_data)
                training_data = []
                idx += 1
                out_path = OUTPUT_DIR / f"{FILE_PREFIX}-{idx}.npy"

    except KeyboardInterrupt:
        print("\n[Ctrl+C] Deteniendo...")
    finally:
        if training_data:
            save_chunk(out_path, training_data)
        cv2.destroyAllWindows()
        total_dir = OUTPUT_DIR.resolve()
        files = list(OUTPUT_DIR.glob(f"{FILE_PREFIX}-*.npy"))
        total_samples = sum(len(np.load(str(f), allow_pickle=True)) for f in files)
        print(f"\n✅ Done. {len(files)} archivos, {total_samples} samples total")
        print(f"   Carpeta: {total_dir}")


if __name__ == "__main__":
    main()
