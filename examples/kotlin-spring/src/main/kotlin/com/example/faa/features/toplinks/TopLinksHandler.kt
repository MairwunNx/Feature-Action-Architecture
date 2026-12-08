package com.example.faa.features.toplinks

import com.example.faa.shared.lib.InvalidInput
import org.springframework.stereotype.Component
import org.springframework.web.servlet.function.ServerRequest
import org.springframework.web.servlet.function.ServerResponse

@Component
class TopLinksHandler(private val topLinks: TopLinksAction) {
    fun handle(request: ServerRequest): ServerResponse {
        val limit = request.param("limit").map { it.toIntOrNull() ?: throw InvalidInput("limit must be an integer") }.orElse(10)
        return ServerResponse.ok().body(topLinks(limit))
    }
}
