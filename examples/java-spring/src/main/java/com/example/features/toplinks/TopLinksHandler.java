package com.example.features.toplinks;

import org.springframework.stereotype.Component;
import org.springframework.web.servlet.function.ServerRequest;
import org.springframework.web.servlet.function.ServerResponse;

@Component
public class TopLinksHandler {

    private final TopLinksAction topLinks;

    TopLinksHandler(TopLinksAction topLinks) {
        this.topLinks = topLinks;
    }

    public ServerResponse handle(ServerRequest request) {
        var limit = request.param("limit").map(Integer::parseInt).orElse(10);
        return ServerResponse.ok().body(topLinks.top(limit));
    }
}
