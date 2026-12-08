package com.example.faa.features.toplinks

import com.example.faa.entities.link.Link
import com.example.faa.features.toplinks.db.TopLinksQuery
import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Test

class TopLinksActionTest {
    private val limits = mutableListOf<Int>()
    private val link = Link("abc123", "https://example.com/", 3)
    private val topLinks = TopLinksAction(TopLinksQuery { limit -> listOf(link).also { limits += limit } })

    @Test
    fun `returns what the query finds`() {
        assertEquals(listOf(link), topLinks(5))
        assertEquals(listOf(5), limits)
    }

    @Test
    fun `clamps the limit to 1 through 10`() {
        topLinks(0)
        topLinks(50)
        assertEquals(listOf(1, 10), limits)
    }
}
