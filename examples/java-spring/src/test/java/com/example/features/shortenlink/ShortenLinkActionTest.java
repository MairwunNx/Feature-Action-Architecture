package com.example.features.shortenlink;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

import com.example.entities.link.Link;
import com.example.entities.link.LinkDal;
import com.example.shared.infra.Config;
import com.example.shared.lib.InvalidInput;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

class ShortenLinkActionTest {

    private final List<Link> saved = new ArrayList<>();
    private final LinkDal fakeDal = new LinkDal(null) {
        @Override
        public Link create(String code, String url) {
            var link = new Link(code, url, 0);
            saved.add(link);
            return link;
        }
    };
    private final ShortenLinkAction shortenLink = new ShortenLinkAction(fakeDal, () -> "abc123", new Config("https://s.example"));

    @Test
    void savesTheUrlUnderANewCode() {
        var shortLink = shortenLink.shorten("https://example.com/a/long/path");

        assertThat(shortLink).isEqualTo(new ShortenLinkAction.ShortLink("abc123", "https://s.example/abc123"));
        assertThat(saved).containsExactly(new Link("abc123", "https://example.com/a/long/path", 0));
    }

    @Test
    void refusesAnythingButHttpAndHttps() {
        assertThatThrownBy(() -> shortenLink.shorten("javascript:alert(1)")).isInstanceOf(InvalidInput.class);
        assertThat(saved).isEmpty();
    }
}
