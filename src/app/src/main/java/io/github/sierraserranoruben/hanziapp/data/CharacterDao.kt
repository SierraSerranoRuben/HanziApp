package io.github.sierraserranoruben.hanziapp.data

import androidx.room.Dao
import androidx.room.Upsert
import androidx.room.Query

@Dao
interface CharacterDao{
    @Upsert
    suspend fun upsertAll(characters: List<CharacterEntity>)

    @Query("SELECT * FROM characters ORDER BY id")
    suspend fun getAll(): List<CharacterEntity>

    @Query("SELECT COUNT(*) FROM characters")
    suspend fun count(): Int
}