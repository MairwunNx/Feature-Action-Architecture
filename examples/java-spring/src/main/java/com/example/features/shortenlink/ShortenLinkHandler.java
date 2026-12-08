package com.example.features.shortenlink;

import com.example.shared.lib.InvalidInput;
import org.springframework.http.HttpStatus;
import org.springframework.http.converter.HttpMessageNotReadableException;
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
        Request body;
        try {
            body = request.body(Request.class);
        } catch (HttpMessageNotReadableException e) {
            throw new InvalidInput("Send JSON with a string \"url\"");
        }
        if (body == null || body.url() == null) throw new InvalidInput("Send JSON with a string \"url\"");
        return ServerResponse.status(HttpStatus.CREATED).body(shortenLink.run(body.url()));
    }
}
