package io.github.sierraserranoruben.hanziapp.domain

import org.junit.Assert.assertEquals
import org.junit.Test

class ForgettingCurveTest {

    @Test
    fun `right after a review recall is certain`() {
        assertEquals(1.0, retrievability(0.0, 10.0), 0.0001)
    }

    @Test
    fun `recall drops as days pass`(){
        assertEquals(0.9403,retrievability(elapsedDays = 5.0, stability = 10.0),0.0001);
        assertEquals(0.9, retrievability(elapsedDays = 10.0, stability = 10.0),0.0001);
        assertEquals(0.8094, retrievability(elapsedDays = 30.0, stability = 10.0), 0.0001);
        assertEquals(0.6928, retrievability(elapsedDays = 100.0, stability = 10.0), 0.0001)
    }

    @Test
    fun `lower retention means longer intervals`() {
        assertEquals(10.0, intervalDays(stability = 10.0, desiredRetention = 0.9), 0.0001);
        assertEquals(4.0256, intervalDays(stability = 10.0 , desiredRetention = 0.95), 0.0001);
        assertEquals(33.1596, intervalDays(stability = 10.0 , desiredRetention = 0.8), 0.0001);
    }
}

