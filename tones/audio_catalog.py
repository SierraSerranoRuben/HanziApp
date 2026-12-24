from pathlib import Path
import hashlib
import json

from tones.audio_entities import Audio, Evaluation


CHARACTERS = {
    1: ("妈", "Madre"),
    2: ("麻", "Cáñamo"),
    3: ("马", "Caballo"),
    4: ("骂", "Regañar"),
}


def calculate_hash(path: Path) -> str:
    """Calculate the SHA-256 hash of an audio file."""

    sha256 = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def create_audio(path: Path) -> Audio:
    """Create an audio record from an MP3 file."""

    _, tone, voice = path.stem.split("_")
    tone = int(tone)

    character, meaning = CHARACTERS[tone]

    return Audio(
        name=path.stem,
        hash=calculate_hash(path),
        character=character,
        tone=tone,
        meaning=meaning,
        path=str(path),
        voice=voice,
    )


def load_audios(folder: Path) -> list[Audio]:
    """Load audio records from a directory."""

    return [
        create_audio(path)
        for path in sorted(folder.glob("*.mp3"))
    ]


def save_catalog(audios: list[Audio], path: Path):
    """Save the audio catalog as JSON."""

    data = [
        {
            **audio.__dict__,
            "evaluations": [
                evaluation.__dict__
                for evaluation in audio.evaluations
            ],
        }
        for audio in audios
    ]

    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def load_catalog(path: Path) -> list[Audio]:
    """Load audio records from JSON."""

    data = json.loads(path.read_text(encoding="utf-8"))

    return [
        Audio(
            **{
                **item,
                "evaluations": [
                    Evaluation(**evaluation)
                    for evaluation in item.get("evaluations", [])
                ],
            }
        )
        for item in data
    ]