package io.github.sierraserranoruben.hanziapp.data

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.Query
import androidx.room.Transaction
import androidx.room.Upsert

@Dao
interface ReviewDao {
    @Query("SELECT * FROM review_cards WHERE characterId = :characterId")
    suspend fun getCard(characterId: Int): ReviewCardEntity?

    @Upsert
    suspend fun upsertCard(card: ReviewCardEntity)

    @Insert
    suspend fun insertLog(log: ReviewLogEntity)

    @Transaction
    suspend fun saveReview(card: ReviewCardEntity, log: ReviewLogEntity) {
        upsertCard(card)
        insertLog(log)
    }
}