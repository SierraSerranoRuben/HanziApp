import json
from pathlib import Path

from urllib.parse import quote
from urllib.request import urlopen

import edge_tts

STROKES_URL = "https://cdn.jsdelivr.net/npm/hanzi-writer-data@2.0.1/{}.json"

FILE_PATH = Path(__file__).resolve()
BASE_PATH = FILE_PATH.parent.parent
OUTPUT_PATH = BASE_PATH / "assets_data" / "characters_seed.json"
ASSETS_PATH = BASE_PATH / "assets_data"

TTS_VOICE = "zh-CN-XiaoxiaoNeural"

STARTER_CHARACTERS = {
    "我": {
        "pinyin": "wǒ",
        "pinyinNumeric": "wo3",
        "meaningEs": "yo",
        "exampleWord": "我们",
        "examplePinyin": "wǒmen",
        "exampleMeaningEs": "nosotros",
    },

    "学": {
        "pinyin": "xué",
        "pinyinNumeric": "xue2",
        "meaningEs": "estudiar, aprender",
        "exampleWord": "学生",
        "examplePinyin": "xuésheng",
        "exampleMeaningEs": "estudiante",
    },

    "了": {
        "pinyin": "le",
        "pinyinNumeric": "le5",
        "meaningEs": "partícula: acción terminada",
        "exampleWord": "好了",
        "examplePinyin": "hǎo le",
        "exampleMeaningEs": "ya está, listo",
    },

    "你": {
        "pinyin": "nǐ",
        "pinyinNumeric": "ni3",
        "meaningEs": "tú",
        "exampleWord": "你好",
        "examplePinyin": "nǐ hǎo",
        "exampleMeaningEs": "hola",
    },
    "他": {
        "pinyin": "tā",
        "pinyinNumeric": "ta1",
        "meaningEs": "él",
        "exampleWord": "他们",
        "examplePinyin": "tāmen",
        "exampleMeaningEs": "ellos",
    },
    "好": {
        "pinyin": "hǎo",
        "pinyinNumeric": "hao3",
        "meaningEs": "bueno, bien",
        "exampleWord": "好吃",
        "examplePinyin": "hǎochī",
        "exampleMeaningEs": "rico, sabroso",
    },
    "是": {
        "pinyin": "shì",
        "pinyinNumeric": "shi4",
        "meaningEs": "ser",
        "exampleWord": "不是",
        "examplePinyin": "bù shì",
        "exampleMeaningEs": "no ser",
    },
    "不": {
        "pinyin": "bù",
        "pinyinNumeric": "bu4",
        "meaningEs": "no",
        "exampleWord": "不好",
        "examplePinyin": "bù hǎo",
        "exampleMeaningEs": "malo, no está bien",
    },
    "人": {
        "pinyin": "rén",
        "pinyinNumeric": "ren2",
        "meaningEs": "persona",
        "exampleWord": "中国人",
        "examplePinyin": "Zhōngguórén",
        "exampleMeaningEs": "chino, china (persona)",
    },
    "大": {
        "pinyin": "dà",
        "pinyinNumeric": "da4",
        "meaningEs": "grande",
        "exampleWord": "大学",
        "examplePinyin": "dàxué",
        "exampleMeaningEs": "universidad",
    },
    "小": {
        "pinyin": "xiǎo",
        "pinyinNumeric": "xiao3",
        "meaningEs": "pequeño",
        "exampleWord": "小学",
        "examplePinyin": "xiǎoxué",
        "exampleMeaningEs": "escuela primaria",
    },
    "中": {
        "pinyin": "zhōng",
        "pinyinNumeric": "zhong1",
        "meaningEs": "centro, medio",
        "exampleWord": "中国",
        "examplePinyin": "Zhōngguó",
        "exampleMeaningEs": "China",
    },
    "国": {
        "pinyin": "guó",
        "pinyinNumeric": "guo2",
        "meaningEs": "país",
        "exampleWord": "国家",
        "examplePinyin": "guójiā",
        "exampleMeaningEs": "país, estado",
    },
    "生": {
        "pinyin": "shēng",
        "pinyinNumeric": "sheng1",
        "meaningEs": "nacer, vida",
        "exampleWord": "医生",
        "examplePinyin": "yīshēng",
        "exampleMeaningEs": "médico",
    },
    "妈": {
        "pinyin": "mā",
        "pinyinNumeric": "ma1",
        "meaningEs": "mamá",
        "exampleWord": "妈妈",
        "examplePinyin": "māma",
        "exampleMeaningEs": "mamá",
    },
    "爸": {
        "pinyin": "bà",
        "pinyinNumeric": "ba4",
        "meaningEs": "papá",
        "exampleWord": "爸爸",
        "examplePinyin": "bàba",
        "exampleMeaningEs": "papá",
    },
    "吃": {
        "pinyin": "chī",
        "pinyinNumeric": "chi1",
        "meaningEs": "comer",
        "exampleWord": "吃饭",
        "examplePinyin": "chīfàn",
        "exampleMeaningEs": "comer",
    },
    "喝": {
        "pinyin": "hē",
        "pinyinNumeric": "he1",
        "meaningEs": "beber",
        "exampleWord": "喝水",
        "examplePinyin": "hē shuǐ",
        "exampleMeaningEs": "beber agua",
    },
    "水": {
        "pinyin": "shuǐ",
        "pinyinNumeric": "shui3",
        "meaningEs": "agua",
        "exampleWord": "水果",
        "examplePinyin": "shuǐguǒ",
        "exampleMeaningEs": "fruta",
    },
    "还": {
        "pinyin": "hái",
        "pinyinNumeric": "hai2",
        "meaningEs": "todavía, además",
        "exampleWord": "还是",
        "examplePinyin": "háishi",
        "exampleMeaningEs": "todavía; o (en preguntas)",
    },
}

def code_point(char: str) -> str:
    """Devuelve el código Unicode de un carácter en hexadecimal. Ej: 学 -> 5b66."""
    unicode_point = ord(char)
    return f"{unicode_point:x}"

def build_entry(entry_id: int, char: str, data: dict, level: int) -> dict:
    """Crea la ficha completa de un carácter: id, datos, nivel y rutas de sus archivos."""
    code = code_point(char)
    return {
        "id": entry_id,
        "hanzi": char,
        **data,
        "level": level,
        "strokeDataFile": f"strokes/{code}.json",
        "audioFile": f"audios/char/{code}.mp3",
        "exampleAudioFile": f"audios/ex/{code}.mp3",
    }

def save_entries(path: Path, entries: list[dict]) -> None:
    """Guarda las entries en un archivo JSON"""
    path.parent.mkdir(parents = True, exist_ok = True)
    json_dict = json.dumps(entries, ensure_ascii=False, indent=2)
    path.write_text(json_dict, encoding="utf-8")

def load_ids(path: Path) -> dict[str, int]:
    """Devuelve el id de cada carácter ya guardado"""
    if not path.exists():
        return {}
    else:
        entries = json.loads(path.read_text(encoding="utf-8"))
        return {entry["hanzi"]: entry["id"] for entry in entries}

def download_strokes(char: str, path: Path) -> None:
    """Descarga los trazos de un carácter en caso de que aún no esten guardados"""
    if path.exists():
        return
    path.parent.mkdir(parents = True, exist_ok = True)
    url = STROKES_URL.format(quote(char))
    with urlopen(url, timeout=30) as response:
        path.write_bytes(response.read())

def count_strokes(path: Path) -> int:
    """Cuenta el número de trazos de un carácter"""
    data = json.loads(path.read_text(encoding="utf-8"))
    return len(data["strokes"])

def generate_audio(text: str, path: Path) -> None:
    """Genera el audio de un texto en caso de que aún no esté guardado"""
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    partial_path = path.with_suffix(".part")
    edge_tts.Communicate(text, TTS_VOICE, rate="-30%").save_sync(str(partial_path))
    partial_path.replace(path)

def main():
    # Caracteres que no se pronuncian bien sueltos: se dice esta palabra en su lugar.
    # AUDIO_TEXTS = {"了": "好了"}
    entries = []
    level = 1

    ids = load_ids(OUTPUT_PATH)
    next_id = max(ids.values(), default=0) + 1

    for char, data in STARTER_CHARACTERS.items():
        if char in ids:
            entry_id = ids[char]
        else:
            entry_id = next_id
            next_id += 1
        entry = build_entry(entry_id, char, data, level)
        strokes_path = ASSETS_PATH / entry["strokeDataFile"]
        download_strokes(char, ASSETS_PATH / entry["strokeDataFile"])
        entry["strokeCount"] = count_strokes(ASSETS_PATH / strokes_path)
        generate_audio(entry["hanzi"], ASSETS_PATH / entry["audioFile"])
        generate_audio(entry["exampleWord"], ASSETS_PATH / entry["exampleAudioFile"])
        entries.append(entry)

    print(f"Nº characters: {len(entries)}")

    save_entries(OUTPUT_PATH, entries)

if __name__ == "__main__":
    main()