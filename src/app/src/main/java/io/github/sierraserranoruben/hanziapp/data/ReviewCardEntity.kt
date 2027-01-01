package io.github.sierraserranoruben.hanziapp.data

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "review_cards")
data class ReviewCardEntity(
    @PrimaryKey val characterId: Int,
    val stability: Double,
    val difficulty: Double,
    val lastReviewDay: Long,
    val dueDay: Long
)