package io.github.sierraserranoruben.hanziapp.data

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "review_logs")
data class ReviewLogEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val characterId: Int,
    val rating: Int,
    val reviewedAt: Long,
    val durationMs: Long,
    val elapsedDays: Long,
    val predictedRecall: Double?
)
