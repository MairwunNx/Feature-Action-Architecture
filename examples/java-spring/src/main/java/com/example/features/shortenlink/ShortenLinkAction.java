package com.example.features.shortenlink;

import com.example.entities.link.LinkDal;
import com.example.shared.infra.Config;
import com.example.shared.lib.InvalidInput;
import com.example.shared.lib.NewCode;
import java.net.URI;
import java.net.URISyntaxException;
import java.util.Set;
import org.springframework.stereotype.Component;

/** Saves a long URL under a new short code. */
@Component
record ShortenLinkAction(LinkDal linkDal, NewCode newCode, Config config) {

    record ShortLink(String code, String shortUrl) {}

    ShortLink shorten(String url) {
        if (!isHttp(url)) throw new InvalidInput("Only http and https links can be shortened");
        var link = linkDal.create(newCode.next(), url);
        return new ShortLink(link.code(), config.baseUrl() + "/" + link.code());
    }

    private static boolean isHttp(String url) {
        try {
            var uri = new URI(url);
            return Set.of("http", "https").contains(uri.getScheme()) && uri.getHost() != null;
        } catch (URISyntaxException | NullPointerException e) {
            return false;
        }
    }
}
