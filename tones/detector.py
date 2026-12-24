from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import parselmouth

from tones.audio_entities import Audio, Evaluation

ALGORITHM = "curva_suave_v1"

# Solo afectan a la medición, no deciden ningún tono.
PITCH_FLOOR = 50      # Hz: la voz más grave que se busca
PITCH_CEILING = 500   # Hz: la voz más aguda que se busca
MAX_JUMP = 6          # semitonos en 0,01 s: ninguna voz cambia tan rápido

# (empieza alto, termina alto) -> tono
TONES = {
    (True, True): 1,    # se mantiene arriba
    (False, True): 2,   # sube
    (False, False): 3,  # se queda abajo
    (True, False): 4,   # baja
}


def longest_segment(frequency: np.ndarray) -> np.ndarray:
    """El tramo de voz más largo sin cortes ni saltos imposibles."""
    segments = [[]]
    for value in frequency:
        current = segments[-1]
        jump = 12 * abs(np.log2(value / current[-1])) if value > 0 and current else 0
        if value == 0 or jump > MAX_JUMP:
            segments.append([])
        if value > 0:
            segments[-1].append(value)
    return np.array(max(segments, key=len))


def extract_height(path: Path) -> np.ndarray:
    """Altura de la voz en Hz, en su tramo continuo más largo."""
    sound = parselmouth.Sound(str(path))
    pitch = sound.to_pitch(
        time_step=0.01, pitch_floor=PITCH_FLOOR, pitch_ceiling=PITCH_CEILING
    )
    return longest_segment(pitch.selected_array["frequency"])


def smooth_curve(freq: np.ndarray) -> np.ndarray:
    """Curva lisa en semitonos: una parábola ajustada a todas las medidas."""
    positions = np.linspace(-1, 1, len(freq))
    semitones = 12 * np.log2(freq)
    parabola = np.polynomial.Polynomial.fit(positions, semitones, deg=2)
    return parabola(positions)


def voice_center(curves: list[np.ndarray]) -> float:
    """Punto medio entre lo más grave y lo más agudo de una voz."""
    heights = np.concatenate(curves)
    return (heights.min() + heights.max()) / 2


def curve_ends(curve: np.ndarray, center: float) -> tuple[float, float]:
    """Semitonos por encima (+) o por debajo (-) del centro al empezar y al terminar."""
    first_half = curve[:len(curve) // 2]
    return float(np.mean(first_half) - center), float(curve[-1] - center)


def classify_tone(curve: np.ndarray, center: float) -> int:
    """Tono según si la curva empieza y termina por encima del centro."""
    start, end = curve_ends(curve, center)
    return TONES[start > 0, end > 0]


def evaluate_audios(audios: list[Audio]) -> None:
    """Clasifica cada audio y guarda el resultado en él."""
    timestamp = datetime.now(timezone.utc).isoformat()

    curves = {
        audio.name: smooth_curve(extract_height(Path(audio.path)))
        for audio in audios
    }
    centers = {
        voice: voice_center([curves[a.name] for a in audios if a.voice == voice])
        for voice in {audio.voice for audio in audios}
    }

    for audio in audios:
        detected = classify_tone(curves[audio.name], centers[audio.voice])
        audio.evaluations.append(
            Evaluation(
                algorithm=ALGORITHM,
                detected_tone=detected,
                correct=detected == audio.tone,
                timestamp=timestamp,
            )
        )