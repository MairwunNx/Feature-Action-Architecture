package com.example.features.toplinks;

import com.example.shared.lib.InvalidInput;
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
        var limit = request.param("limit").map(TopLinksHandler::parseLimit).orElse(10);
        return ServerResponse.ok().body(topLinks.run(limit));
    }

    private static int parseLimit(String limit) {
        try {
            return Integer.parseInt(limit);
        } catch (NumberFormatException e) {
            throw new InvalidInput("limit must be an integer");
        }
    }
}
