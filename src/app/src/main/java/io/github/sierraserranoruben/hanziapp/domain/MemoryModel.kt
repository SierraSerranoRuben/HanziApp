package io.github.sierraserranoruben.hanziapp.domain

import kotlin.math.exp
import kotlin.math.min
import kotlin.math.pow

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
private fun rawInitialDifficulty(rating: Rating): Double {
    return DEFAULT_PARAMETERS[4] - exp(DEFAULT_PARAMETERS[5] * (rating.value - 1)) + 1
}

fun initialDifficulty(rating: Rating): Double {
    return rawInitialDifficulty(rating).coerceIn(1.0, 10.0)
}

/** Dificultad después de repasar un carácter. */
fun nextDifficulty(difficulty: Double, rating: Rating): Double {
    val change = - DEFAULT_PARAMETERS[6] * (rating.value - 3)
    val damped = difficulty + (change) * (10 - difficulty) / 9
    val target = rawInitialDifficulty(Rating.EASY)
    val next = DEFAULT_PARAMETERS[7] * target + (1 - DEFAULT_PARAMETERS[7]) * damped
    return next.coerceIn(1.0, 10.0)
}

/** Estabilidad después de recordar un carácter. */
fun stabilityAfterRecall(
    difficulty: Double,
    stability: Double,
    retrievability: Double,
    rating: Rating,
): Double {
    val ease = 11 - difficulty
    val saturation = stability.pow(-DEFAULT_PARAMETERS[9])
    val surprise = exp(((1 - retrievability) * DEFAULT_PARAMETERS[10])) - 1
    val button = when (rating) {
        Rating.HARD -> DEFAULT_PARAMETERS[15]
        Rating.EASY -> DEFAULT_PARAMETERS[16]
        else -> 1.0
    }
    val growth = exp(DEFAULT_PARAMETERS[8]) * ease * saturation * surprise * button
    return stability * (1 + growth)
}

/** Estabilidad después de olvidar un carácter. */
fun stabilityAfterForgetting(
    difficulty: Double,
    stability: Double,
    retrievability: Double,
): Double {
    val ease = difficulty.pow(-DEFAULT_PARAMETERS[12])
    val previous = (stability + 1).pow(DEFAULT_PARAMETERS[13]) - 1
    val margin = exp((1 - retrievability) * DEFAULT_PARAMETERS[14])
    val next = DEFAULT_PARAMETERS[11] * ease * previous * margin
    val limit = stability / exp(DEFAULT_PARAMETERS[17] * DEFAULT_PARAMETERS[18])
    return min(next, limit)
}

/** Estabilidad al repasar otra vez el mismo día. */
fun stabilityAfterSameDay(stability: Double, rating: Rating): Double {
    val power = exp(DEFAULT_PARAMETERS[17] * (rating.value - 3 + DEFAULT_PARAMETERS[18]))
    val increase = power * stability.pow(- DEFAULT_PARAMETERS[19])
    return if (rating == Rating.AGAIN) {
        stability * increase
    } else {
        stability * increase.coerceAtLeast(1.0)
    }
}