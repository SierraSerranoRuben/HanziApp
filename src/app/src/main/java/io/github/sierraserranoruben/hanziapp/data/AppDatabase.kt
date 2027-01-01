package io.github.sierraserranoruben.hanziapp.data

import androidx.room.Database
import androidx.room.RoomDatabase

@Database(
    entities = [CharacterEntity::class, ReviewCardEntity::class, ReviewLogEntity::class],
    version = 2,
    exportSchema = false,
)
abstract class AppDatabase : RoomDatabase() {
    abstract fun characterDao(): CharacterDao
    abstract fun reviewDao(): ReviewDao
}
