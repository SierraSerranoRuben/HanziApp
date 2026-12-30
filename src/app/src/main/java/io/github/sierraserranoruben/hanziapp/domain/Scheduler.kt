package io.github.sierraserranoruben.hanziapp.domain

/** Lo que FSRS sabe sobre tu memoria de un carácter. */
data class MemoryState(
    val stability: Double,
    val difficulty: Double,
)

/** Estado de la memoria después de pulsar un botón. */
fun review(state: MemoryState?, elapsedDays: Double, rating: Rating): MemoryState {
    // Primera vez que se ve el carácter: solo cuenta el botón
    if (state == null) {
        return MemoryState(initialStability(rating), initialDifficulty(rating))
    }

    // Probabilidad que había de recordarlo justo antes de repasar
    val recall = retrievability(elapsedDays, state.stability)

    // Olvidado: la estabilidad baja. Recordado: crece.
    val stability = when {
        elapsedDays < 1.0 -> stabilityAfterSameDay(state.stability, rating)
        rating == Rating.AGAIN -> stabilityAfterForgetting(state.difficulty, state.stability, recall)
        else -> stabilityAfterRecall(state.difficulty, state.stability, recall, rating)
    }

    return MemoryState(stability, nextDifficulty(state.difficulty, rating))
}