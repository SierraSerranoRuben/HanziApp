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
        assertEquals(0.9403, retrievability(5.0, 10.0), 0.0001);
        assertEquals(0.9, retrievability(10.0, 10.0), 0.0001);
        assertEquals(0.8094, retrievability(30.0, 10.0), 0.0001);
        assertEquals(0.6928, retrievability(100.0, 10.0), 0.0001)
    }
}

