package com.example.faa.features.shortenlink

import org.springframework.http.HttpStatus
import org.springframework.stereotype.Component
import org.springframework.web.servlet.function.ServerRequest
import org.springframework.web.servlet.function.ServerResponse
import org.springframework.web.servlet.function.body

private data class ShortenRequest(val url: String)

@Component
class ShortenLinkHandler(private val shortenLink: ShortenLinkAction) {
    fun handle(request: ServerRequest): ServerResponse =
        ServerResponse.status(HttpStatus.CREATED).body(shortenLink(request.body<ShortenRequest>().url))
}
