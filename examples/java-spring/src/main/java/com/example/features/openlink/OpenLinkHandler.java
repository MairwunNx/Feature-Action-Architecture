package com.example.features.openlink;

import java.net.URI;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Component;
import org.springframework.web.servlet.function.ServerRequest;
import org.springframework.web.servlet.function.ServerResponse;

@Component
public class OpenLinkHandler {

    private final OpenLinkAction openLink;

    OpenLinkHandler(OpenLinkAction openLink) {
        this.openLink = openLink;
    }

    public ServerResponse handle(ServerRequest request) {
        var url = openLink.open(request.pathVariable("code"));
        return ServerResponse.status(HttpStatus.FOUND).location(URI.create(url)).build();
    }
}
