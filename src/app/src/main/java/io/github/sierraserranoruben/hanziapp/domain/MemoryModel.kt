package io.github.sierraserranoruben.hanziapp.domain

import kotlin.math.exp

/** Parámetros por defecto de FSRS-6. */
val DEFAULT_PARAMETERS = listOf(
    0.212, 1.2931, 2.3065, 8.2956, 6.4133, 0.8334, 3.0194,
    0.001, 1.8722, 0.1666, 0.796, 1.4835, 0.0614, 0.2629,
    1.6483, 0.6014, 1.8729, 0.5425, 0.0912, 0.0658, 0.1542,
)

/** Estabilidad tras ver un carácter por primera vez. */
fun initialStability(rating: Rating): Double {
    return DEFAULT_PARAMETERS[rating.value - 1]
}

/** Dificultad tras ver un carácter por primera vez, de 1 (fácil) a 10 (difícil). */
fun initialDifficulty(rating: Rating): Double {
    val difficulty = DEFAULT_PARAMETERS[4] - exp(DEFAULT_PARAMETERS[5] * (rating.value - 1)) + 1
    return difficulty.coerceIn(1.0, 10.0)
}