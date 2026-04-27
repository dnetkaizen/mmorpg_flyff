import base64
import io
import os
import numpy as np
from PIL import Image
import easyocr

# EasyOCR reader — loads once at startup
reader = easyocr.Reader(['en'], gpu=False, verbose=False)

# Known dangerous mob names (extend as needed)
DANGEROUS_MOBS = {
    'Red Meteonyker', 'Lord Rarugom', 'Shade',
    'Dark Traseia', 'Syliaca', 'Oricalkum',
}

AGGRESSIVE_MOBS = {
    'Lawolf', 'Burudeng', 'Nyangnyang',
    'Cute Nyangnyang', 'Leyena',
}


def analyze_frame(b64_screenshot: str) -> dict:
    """
    Analyzes a base64 PNG screenshot of the target panel.
    Returns mob classification.
    """
    # Decode image
    img_bytes = base64.b64decode(b64_screenshot)
    img = Image.open(io.BytesIO(img_bytes)).convert('RGB')
    arr = np.array(img)

    # Step 1: OCR — read mob name from panel
    results = reader.readtext(arr, detail=1, paragraph=False)
    mob_name = _extract_mob_name(results)

    # Step 2: Classify by name color (pixel analysis fallback)
    name_color = _detect_name_color(arr)

    # Step 3: Cross-reference with known mob lists
    mob_type = _classify(mob_name, name_color)

    return {
        'name':       mob_name,
        'type':       mob_type,
        'safe':       mob_type == 'normal',
        'name_color': name_color,
        'confidence': _confidence(results),
    }


def _extract_mob_name(ocr_results: list) -> str:
    if not ocr_results:
        return 'unknown'
    # Take the text block with highest confidence
    best = max(ocr_results, key=lambda r: r[2])
    return best[1].strip()


def _detect_name_color(arr: np.ndarray) -> str:
    """
    Analyzes pixel color of the name text area.
    Top 40% of the image, center 20-80% x.
    """
    h, w = arr.shape[:2]
    region = arr[:int(h * 0.4), int(w * 0.2):int(w * 0.8)]

    red = white = yellow = total = 0
    for row in region[::2]:
        for px in row[::2]:
            r, g, b = int(px[0]), int(px[1]), int(px[2])
            lum = (r + g + b) / 3
            if lum < 120:
                continue
            total += 1
            if r > 190 and g > 190 and b > 190:
                white += 1
            elif r > 190 and g < 80 and b < 80:
                red += 1
            elif r > 200 and g > 140 and b < 80:
                yellow += 1

    if total == 0:
        return 'unknown'

    red_r = red / total
    yellow_r = yellow / total
    white_r = white / total

    if red_r > 0.10:
        return 'red'
    if yellow_r > 0.10:
        return 'yellow'
    if white_r > 0.05:
        return 'white'
    return 'unknown'


def _classify(name: str, color: str) -> str:
    name_lower = name.lower()

    # Check known dangerous
    for mob in DANGEROUS_MOBS:
        if mob.lower() in name_lower:
            return 'dangerous'

    # Check known aggressive
    for mob in AGGRESSIVE_MOBS:
        if mob.lower() in name_lower:
            return 'aggressive'

    # Fall back to color detection
    if color == 'red':
        return 'dangerous'
    if color == 'yellow':
        return 'aggressive'

    return 'normal'


def _confidence(results: list) -> float:
    if not results:
        return 0.0
    return float(max(r[2] for r in results))
