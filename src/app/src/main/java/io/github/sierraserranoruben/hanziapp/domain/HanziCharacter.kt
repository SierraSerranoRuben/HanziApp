package io.github.sierraserranoruben.hanziapp.domain

import kotlinx.serialization.Serializable

@Serializable
data class HanziCharacter(
    val id: Int,
    val hanzi: String,
    val pinyin: String,
    val pinyinNumeric: String,
    val meaningEs: String,
    val exampleWord: String,
    val examplePinyin: String,
    val exampleMeaningEs: String,
    val level: Int,
    val strokeDataFile: String,
    val audioFile: String,
    val exampleAudioFile: String,
    val strokeCount: Int
)
