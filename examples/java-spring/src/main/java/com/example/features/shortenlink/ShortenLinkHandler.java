package com.example.features.shortenlink;

import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Component;
import org.springframework.web.servlet.function.ServerRequest;
import org.springframework.web.servlet.function.ServerResponse;

/** The only public class of the feature: the action and its types stay package-private. */
@Component
public class ShortenLinkHandler {

    private record Request(String url) {}

    private final ShortenLinkAction shortenLink;

    ShortenLinkHandler(ShortenLinkAction shortenLink) {
        this.shortenLink = shortenLink;
    }

    public ServerResponse handle(ServerRequest request) throws Exception {
        var url = request.body(Request.class).url();
        return ServerResponse.status(HttpStatus.CREATED).body(shortenLink.shorten(url));
    }
}
