package com.example.faa.features.openlink

import org.springframework.http.HttpStatus
import org.springframework.stereotype.Component
import org.springframework.web.servlet.function.ServerRequest
import org.springframework.web.servlet.function.ServerResponse
import java.net.URI

@Component
class OpenLinkHandler(private val openLink: OpenLinkAction) {
    fun handle(request: ServerRequest): ServerResponse =
        ServerResponse.status(HttpStatus.FOUND).location(URI(openLink(request.pathVariable("code")))).build()
}
