package com.example.faa.app

import com.example.faa.features.openlink.OpenLinkHandler
import com.example.faa.features.shortenlink.ShortenLinkHandler
import com.example.faa.features.toplinks.TopLinksHandler
import com.example.faa.shared.lib.InvalidInput
import com.example.faa.shared.lib.NotFound
import org.springframework.context.annotation.Bean
import org.springframework.context.annotation.Configuration
import org.springframework.http.HttpStatus
import org.springframework.web.servlet.function.ServerResponse
import org.springframework.web.servlet.function.router

@Configuration
class Routes {
    @Bean
    fun router(shortenLink: ShortenLinkHandler, openLink: OpenLinkHandler, topLinks: TopLinksHandler) = router {
        POST("/links", shortenLink::handle)
        GET("/links/top", topLinks::handle)
        // Spring forwards a failed request to /error: let that path through to Spring.
        (GET("/{code}") and !path("/error")).invoke(openLink::handle)
        // The only place that turns the shared errors into HTTP codes.
        onError<InvalidInput> { e, _ -> error(HttpStatus.BAD_REQUEST, e) }
        onError<NotFound> { e, _ -> error(HttpStatus.NOT_FOUND, e) }
    }

    private fun error(status: HttpStatus, e: Throwable) = ServerResponse.status(status).body(mapOf("error" to e.message))
}
