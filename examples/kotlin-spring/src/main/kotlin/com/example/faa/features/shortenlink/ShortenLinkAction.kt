package com.example.faa.features.shortenlink

import com.example.faa.entities.link.LinkDal
import com.example.faa.shared.infra.Config
import com.example.faa.shared.lib.InvalidInput
import com.example.faa.shared.lib.NewCode
import org.springframework.stereotype.Component
import java.net.URI

data class ShortLink(val code: String, val shortUrl: String)

/** Saves a long URL under a new short code. */
@Component
class ShortenLinkAction(private val linkDal: LinkDal, private val newCode: NewCode, private val config: Config) {
    operator fun invoke(url: String): ShortLink {
        val scheme = runCatching { URI(url) }.getOrNull()?.takeIf { it.isAbsolute && it.host != null }?.scheme
        if (scheme != "http" && scheme != "https") throw InvalidInput("Only http and https links can be shortened")
        val link = linkDal.create(newCode(), url)
        return ShortLink(link.code, "${config.baseUrl}/${link.code}")
    }
}
