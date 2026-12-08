package com.example.faa.features.openlink

import com.example.faa.entities.link.Link
import com.example.faa.entities.link.LinkDal
import com.example.faa.shared.lib.NotFound
import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Test
import org.junit.jupiter.api.assertThrows

class OpenLinkActionTest {
    private val links = mutableMapOf("abc123" to Link("abc123", "https://example.com/", 0))

    private val fakeDal = object : LinkDal {
        override fun create(code: String, url: String) = Link(code, url, 0).also { links[code] = it }
        override fun findByCode(code: String) = links[code]
        override fun addClick(code: String) {
            links.computeIfPresent(code) { _, link -> link.copy(clicks = link.clicks + 1) }
        }
    }

    private val openLink = OpenLinkAction(fakeDal)

    @Test
    fun `returns the URL and counts the click`() {
        assertEquals("https://example.com/", openLink("abc123"))
        assertEquals(1, links.getValue("abc123").clicks)
    }

    @Test
    fun `an unknown code is not found`() {
        assertThrows<NotFound> { openLink("nope") }
    }
}
