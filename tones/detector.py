from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import parselmouth

from tones.audio_entities import Audio, Evaluation

ALGORITHM = "ideal_shapes"

# Forma de cada tono en la escala de 5 niveles (1 = grave, 5 = agudo).
# El 3 suele describirse como 2-1-4, pero suelto muchas veces sube menos.
TONE_SHAPES = {
    1: [5, 5],     # igual
    2: [3, 5],     # sube
    3: [2, 1, 2],  # baja y luego sube
    4: [5, 1],     # baja
}

# Cuánto mide cada nivel. De 1 a 5 hay 8 semitonos.
SEMITONES_PER_LEVEL = 2

POINTS = 20

# Parte inicial que se ignora: la consonante, antes de que la vocal se estabilice.
START_FRACTION = 0.2


def extract_height(path: Path) -> np.ndarray:
    """Altura de la voz en Hz, solo donde se detecta voz."""
    sound = parselmouth.Sound(str(path))
    frequency = sound.to_pitch().selected_array["frequency"]
    return frequency[frequency > 0]


def resample_curve(curve: np.ndarray, points: int = POINTS) -> np.ndarray:
    """La misma curva, con una cantidad fija de valores."""
    original_positions = np.linspace(0, 1, len(curve))
    new_positions = np.linspace(0, 1, points)
    return np.interp(new_positions, original_positions, curve)


def keep_shape(curve: np.ndarray) -> np.ndarray:
    """Quita el inicio y centra la curva en 0: solo queda cómo se mueve."""
    curve = curve[round(len(curve) * START_FRACTION):]
    return curve - np.mean(curve)


def audio_shape(freq: np.ndarray) -> np.ndarray:
    """Forma de un audio, en semitonos."""
    semitones = 12 * np.log2(freq / freq[0])
    return keep_shape(resample_curve(semitones))


def ideal_shape(levels: list[int]) -> np.ndarray:
    """Forma ideal de un tono, en semitonos."""
    semitones = np.array(levels) * SEMITONES_PER_LEVEL
    return keep_shape(resample_curve(semitones))


def initial_slope(shape: np.ndarray) -> float:
    """Pendiente de la primera mitad: positiva si sube, negativa si baja."""
    half = shape[:len(shape) // 2]
    return np.polyfit(np.arange(len(half)), half, 1)[0]


def classify_tone(freq: np.ndarray, reference: float) -> int:
    """Tono según la forma; la pendiente y la altura resuelven las dudas."""
    shape = audio_shape(freq)
    distances = {
        tone: np.mean(np.abs(shape - ideal_shape(levels)))
        for tone, levels in TONE_SHAPES.items()
    }
    tone = min(distances, key=distances.get)

    # 2 y 3 acaban subiendo: los separa cómo empiezan.
    if tone in (2, 3):
        return 2 if initial_slope(shape) > 0 else 3

    # 1 y 3 bajo son planos: los separa la altura.
    if tone == 1 and np.median(freq) < reference:
        return 3

    return tone


def evaluate_audios(audios: list[Audio]) -> None:
    """Clasifica cada audio y guarda el resultado en él."""
    timestamp = datetime.now(timezone.utc).isoformat()

    heights = {audio.name: extract_height(Path(audio.path)) for audio in audios}

    # Altura habitual de cada voz, con todos sus audios.
    references = {
        voice: np.median(
            np.concatenate([heights[a.name] for a in audios if a.voice == voice])
        )
        for voice in {audio.voice for audio in audios}
    }

    for audio in audios:
        detected = classify_tone(heights[audio.name], references[audio.voice])
        audio.evaluations.append(
            Evaluation(
                algorithm=ALGORITHM,
                detected_tone=detected,
                correct=detected == audio.tone,
                timestamp=timestamp,
            )
        )