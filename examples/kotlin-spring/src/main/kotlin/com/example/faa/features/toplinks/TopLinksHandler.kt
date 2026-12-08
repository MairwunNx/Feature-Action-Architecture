package com.example.faa.features.toplinks

import org.springframework.stereotype.Component
import org.springframework.web.servlet.function.ServerRequest
import org.springframework.web.servlet.function.ServerResponse

@Component
class TopLinksHandler(private val topLinks: TopLinksAction) {
    fun handle(request: ServerRequest): ServerResponse =
        ServerResponse.ok().body(topLinks(request.param("limit").orElse(null)?.toIntOrNull() ?: 10))
}
