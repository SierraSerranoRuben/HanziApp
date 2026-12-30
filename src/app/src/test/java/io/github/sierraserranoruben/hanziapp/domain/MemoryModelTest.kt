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
    @Test
    fun `first rating sets initial difficulty`() {
        assertEquals(6.4133, initialDifficulty(Rating.AGAIN), 0.0001);
        assertEquals(5.1122, initialDifficulty(Rating.HARD), 0.0001);
        assertEquals(2.1181, initialDifficulty(Rating.GOOD), 0.0001);
        assertEquals(1.0, initialDifficulty(Rating.EASY), 0.0001)
        // HARD -> 5.1122
        // GOOD -> 2.1181
        // EASY -> 1.0
    }

    @Test
    fun `reviews change difficulty`(){
        assertEquals(8.3418, nextDifficulty(5.0, Rating.AGAIN), 0.0001);
        assertEquals(6.666, nextDifficulty(5.0, Rating.HARD), 0.0001);
        assertEquals(4.9902, nextDifficulty(5.0, Rating.GOOD), 0.0001);
        assertEquals(3.3145, nextDifficulty(5.0, Rating.EASY), 0.0001);
    }

    @Test
    fun `recalling increases stability`(){
        assertEquals(23.2469, stabilityAfterRecall(5.0, 10.0, 0.9, Rating.HARD), 0.0001);
        assertEquals(32.0267, stabilityAfterRecall(5.0, 10.0, 0.9, Rating.GOOD), 0.0001);
        assertEquals(51.2539, stabilityAfterRecall(5.0, 10.0, 0.9, Rating.EASY), 0.0001);
        assertEquals(81.7064, stabilityAfterRecall(5.0, 10.0, 0.7, Rating.GOOD), 0.0001);
    }

    @Test
    fun `forgetting reduces stability`(){
        assertEquals(1.392, stabilityAfterForgetting(5.0, 10.0, 0.9), 0.0001);
        assertEquals(1.3524, stabilityAfterForgetting(8.0, 10.0, 0.9), 0.0001);
        assertEquals(3.7473, stabilityAfterForgetting(5.0, 100.0, 0.9), 0.0001);
        assertEquals(1.9356, stabilityAfterForgetting(5.0, 10.0, 0.7), 0.0001);
        assertEquals(0.4759, stabilityAfterForgetting(1.0, 0.5, 0.3), 0.0001);
    }

    @Test
    fun `same day reviews barely change stability`() {
        assertEquals(0.0834, stabilityAfterSameDay(0.212, Rating.AGAIN), 0.0001);
        assertEquals(0.212, stabilityAfterSameDay(0.212, Rating.HARD), 0.0001);
        assertEquals(0.2467, stabilityAfterSameDay(0.212, Rating.GOOD), 0.0001);
        assertEquals(0.4244, stabilityAfterSameDay(0.212, Rating.EASY), 0.0001);
    }
}

