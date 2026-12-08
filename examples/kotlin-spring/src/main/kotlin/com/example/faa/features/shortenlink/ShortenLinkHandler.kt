package com.example.faa.features.shortenlink

import com.example.faa.shared.lib.InvalidInput
import org.springframework.http.HttpStatus
import org.springframework.http.converter.HttpMessageNotReadableException
import org.springframework.stereotype.Component
import org.springframework.web.servlet.function.ServerRequest
import org.springframework.web.servlet.function.ServerResponse
import org.springframework.web.servlet.function.body

private data class ShortenRequest(val url: String)

@Component
class ShortenLinkHandler(private val shortenLink: ShortenLinkAction) {
    fun handle(request: ServerRequest): ServerResponse {
        val body = try {
            request.body<ShortenRequest>()
        } catch (_: HttpMessageNotReadableException) {
            throw InvalidInput("Send JSON with a string \"url\"")
        }
        return ServerResponse.status(HttpStatus.CREATED).body(shortenLink(body.url))
    }
}
