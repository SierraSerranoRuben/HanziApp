package io.github.sierraserranoruben.hanziapp.domain

import kotlin.math.pow

private const val DECAY = 0.1542

/** Probabilidad de recordar algo tras x [elapsedDays] días */
fun retrievability(elapsedDays: Double, stability: Double): Double{
    val factor = 0.9.pow(x = (-1 / DECAY)) - 1
    return (1 + (factor * elapsedDays) / stability).pow (x = - DECAY)
}
