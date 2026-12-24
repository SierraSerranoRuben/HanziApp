from pathlib import Path

from tones.audio_catalog import load_audios, save_catalog
from tones.detector import evaluate_audios


BASE_DIR = Path(__file__).resolve().parent

PATH_MUESTRAS = BASE_DIR / "tones" / "samples" / "adjust"
PATH_CATALOG = BASE_DIR / "audio_catalog.json"


def main():
    if not PATH_MUESTRAS.is_dir():
        raise SystemExit(f"No existe la carpeta: {PATH_MUESTRAS}")

    audios = load_audios(PATH_MUESTRAS)

    evaluate_audios(audios)

    for audio in audios:
        result = audio.evaluations[-1]
        mark = "bien" if result.correct else "MAL"
        print(f"{audio.name}: detectado {result.detected_tone} ({mark})")

    hits = sum(audio.evaluations[-1].correct for audio in audios)
    print(f"\nAciertos: {hits} de {len(audios)}")

    save_catalog(audios, PATH_CATALOG)


if __name__ == "__main__":
    main()