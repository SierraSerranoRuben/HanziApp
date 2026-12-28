package io.github.sierraserranoruben.hanziapp.domain

import kotlin.math.pow

private const val DECAY = 0.1542
private val FACTOR = 0.9.pow(-1 / DECAY) - 1

/** Probabilidad de recordar algo tras x [elapsedDays] días */
fun retrievability(elapsedDays: Double, stability: Double): Double {
    return (1 + (FACTOR * elapsedDays) / stability).pow(-DECAY)
}

/** Días hasta que la probabilidad de recordar baja a [desiredRetention]. */
fun intervalDays(stability: Double, desiredRetention: Double): Double {
    return (stability / FACTOR) * (desiredRetention.pow(-1 / DECAY) - 1)
}
