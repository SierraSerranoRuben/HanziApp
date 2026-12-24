from pathlib import Path
import sys

from tones.audio_catalog import load_audios, save_catalog
from tones.detector import evaluate_audios


BASE_DIR = Path(__file__).resolve().parent

PATH_MUESTRAS = BASE_DIR / "tones" / "samples" / "adjust"
PATH_CATALOG = BASE_DIR / "audio_catalog.json"


def main():
    folder_name = sys.argv[1] if len(sys.argv) > 1 else "adjust"
    folder = BASE_DIR / "tones" / "samples" / folder_name
    catalog = BASE_DIR / f"audio_catalog_{folder_name}.json"

    if not folder.is_dir():
        raise SystemExit(f"No existe la carpeta: {folder}")

    audios = load_audios(folder)

    evaluate_audios(audios)

    for audio in audios:
        result = audio.evaluations[-1]
        mark = "bien" if result.correct else "MAL"
        print(f"{audio.name}: detectado {result.detected_tone} ({mark})")

    hits = sum(audio.evaluations[-1].correct for audio in audios)
    print(f"\nAciertos: {hits} de {len(audios)}")

    save_catalog(audios, catalog)


if __name__ == "__main__":
    main()