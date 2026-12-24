from pathlib import Path

import numpy as np

from tones.detector import classify_tone, load_curves

FOLDER = Path(__file__).resolve().parent / "samples" / "adjust"

# Tres formas de mirar la misma curva
VIEWS = {
    "altura": lambda curve: curve,
    "forma": lambda curve: curve - np.mean(curve),
    "derivada": lambda curve: np.diff(curve),
}

curves = load_curves(FOLDER)

print("CURVAS (semitonos, 10 de los 20 valores)")
for voice, by_tone in curves.items():
    for tone, curve in sorted(by_tone.items()):
        print(f"{voice:9} {tone}:", " ".join(f"{value:5.1f}" for value in curve[::2]))

print("\nACIERTOS")
for name, view in VIEWS.items():
    hits = 0
    total = 0
    detail = []
    for voice, by_tone in curves.items():
        models = [
            (tone, view(curve))
            for other, other_tones in curves.items()
            if other != voice
            for tone, curve in other_tones.items()
        ]
        for tone, curve in sorted(by_tone.items()):
            detected = classify_tone(view(curve), models)
            hits += detected == tone
            total += 1
            detail.append(f"{tone}->{detected}")
    print(f"{name:9} {hits}/{total}  ", " ".join(detail))