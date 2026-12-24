from dataclasses import dataclass, field


@dataclass
class Evaluation:
    algorithm: str
    detected_tone: int
    correct: bool
    timestamp: str


@dataclass
class Audio:
    name: str
    hash: str
    character: str
    tone: int
    meaning: str
    path: str
    voice: str
    evaluations: list[Evaluation] = field(default_factory=list)