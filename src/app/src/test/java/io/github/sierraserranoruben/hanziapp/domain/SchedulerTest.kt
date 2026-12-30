package io.github.sierraserranoruben.hanziapp.domain

import org.junit.Assert.assertEquals
import org.junit.Test

class SchedulerTest {

    @Test
    fun `a character is learned, forgotten and relearned`() {
        var state = review(null, 0.0, Rating.GOOD)
        assertEquals(2.3065, state.stability, 0.0001)
        assertEquals(2.1181, state.difficulty, 0.0001)

        state = review(state, 2.0, Rating.GOOD)
        assertEquals(10.9643, state.stability, 0.0001)
        assertEquals(2.1112, state.difficulty, 0.0001)

        state = review(state, 11.0, Rating.GOOD)
        assertEquals(46.2802, state.stability, 0.0001)
        assertEquals(2.1043, state.difficulty, 0.0001)

        state = review(state, 46.0, Rating.AGAIN)
        assertEquals(2.9326, state.stability, 0.0001)
        assertEquals(7.39, state.difficulty, 0.0001)

        state = review(state, 3.0, Rating.GOOD)
        assertEquals(7.7782, state.stability, 0.0001)
        assertEquals(7.3778, state.difficulty, 0.0001)
    }

    @Test
    fun `a character is repeated on the same day`() {
        val tenMinutes = 10.0 / (24 * 60)

        var state = review(null, 0.0, Rating.AGAIN)
        assertEquals(0.212, state.stability, 0.0001)

        state = review(state, tenMinutes, Rating.GOOD)
        assertEquals(0.2467, state.stability, 0.0001)

        state = review(state, 1.0, Rating.GOOD)
        assertEquals(2.0215, state.stability, 0.0001)

        val again = review(MemoryState(2.3065, 5.0), tenMinutes, Rating.AGAIN)
        assertEquals(0.7751, again.stability, 0.0001)
    }
}