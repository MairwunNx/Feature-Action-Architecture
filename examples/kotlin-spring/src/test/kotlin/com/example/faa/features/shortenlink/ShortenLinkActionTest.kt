package com.example.faa.features.shortenlink

import com.example.faa.entities.link.Link
import com.example.faa.entities.link.LinkDal
import com.example.faa.shared.infra.Config
import com.example.faa.shared.lib.InvalidInput
import com.example.faa.shared.lib.NewCode
import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Test
import org.junit.jupiter.api.assertThrows

class ShortenLinkActionTest {
    private val saved = mutableMapOf<String, String>()

    private val fakeDal = object : LinkDal {
        override fun create(code: String, url: String) = Link(code, url, 0).also { saved[code] = url }
        override fun findByCode(code: String) = null
        override fun addClick(code: String) = Unit
    }

    private val shortenLink = ShortenLinkAction(fakeDal, NewCode { "abc123" }, Config(baseUrl = "https://s.example"))

    @Test
    fun `saves the URL under a new code`() {
        assertEquals(ShortLink("abc123", "https://s.example/abc123"), shortenLink("https://example.com/a/long/path"))
        assertEquals(mapOf("abc123" to "https://example.com/a/long/path"), saved)
    }

    @Test
    fun `refuses anything but http and https`() {
        assertThrows<InvalidInput> { shortenLink("javascript:alert(1)") }
    }
}
