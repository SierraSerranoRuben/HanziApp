package io.github.sierraserranoruben.hanziapp.domain

import org.junit.Assert.assertEquals
import org.junit.Test

class MemoryModelTest {

    @Test
    fun `first rating sets initial stability`() {
        assertEquals(0.212, initialStability(Rating.AGAIN), 0.0001);
        assertEquals(1.2931, initialStability(Rating.HARD), 0.0001);
        assertEquals(2.3065, initialStability(Rating.GOOD), 0.0001);
        assertEquals(8.2956, initialStability(Rating.EASY), 0.0001)
        // HARD -> 1.2931
        // GOOD -> 2.3065
        // EASY -> 8.2956
    }
}