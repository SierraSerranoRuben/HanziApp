package io.github.sierraserranoruben.hanziapp.data

import io.github.sierraserranoruben.hanziapp.domain.HanziCharacter

fun HanziCharacter.toEntity() = CharacterEntity(
    id = id,
    hanzi = hanzi,
    pinyin = pinyin,
    pinyinNumeric = pinyinNumeric,
    meaningEs = meaningEs,
    exampleWord = exampleWord,
    examplePinyin = examplePinyin,
    exampleMeaningEs = exampleMeaningEs,
    level = level,
    strokeDataFile = strokeDataFile,
    audioFile = audioFile,
    exampleAudioFile = exampleAudioFile,
    strokeCount = strokeCount
)
