package com.example.app;

import com.example.features.openlink.OpenLinkHandler;
import com.example.features.shortenlink.ShortenLinkHandler;
import com.example.features.toplinks.TopLinksHandler;
import com.example.shared.lib.InvalidInput;
import com.example.shared.lib.NotFound;
import java.util.Map;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.http.HttpStatus;
import org.springframework.web.servlet.function.RouterFunction;
import org.springframework.web.servlet.function.ServerResponse;

import static org.springframework.web.servlet.function.RequestPredicates.GET;
import static org.springframework.web.servlet.function.RequestPredicates.path;
import static org.springframework.web.servlet.function.RouterFunctions.route;

/** Every route and the mapping of the two shared errors live in one place. */
@Configuration
class Routes {

    @Bean
    RouterFunction<ServerResponse> links(ShortenLinkHandler shortenLink, OpenLinkHandler openLink, TopLinksHandler topLinks) {
        return route()
            .POST("/links", shortenLink::handle)
            .GET("/links/top", topLinks::handle)
            // Spring forwards a failed request to /error: let that path through to Spring.
            .route(GET("/{code}").and(path("/error").negate()), openLink::handle)
            .onError(InvalidInput.class, (error, request) -> error(HttpStatus.BAD_REQUEST, error))
            .onError(NotFound.class, (error, request) -> error(HttpStatus.NOT_FOUND, error))
            .build();
    }

    private static ServerResponse error(HttpStatus status, Throwable error) {
        return ServerResponse.status(status).body(Map.of("error", error.getMessage()));
    }
}
