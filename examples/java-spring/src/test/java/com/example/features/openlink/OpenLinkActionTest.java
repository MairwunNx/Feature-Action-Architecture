package com.example.features.openlink;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

import com.example.entities.link.Link;
import com.example.entities.link.LinkDal;
import com.example.shared.lib.NotFound;
import java.util.HashMap;
import java.util.Map;
import java.util.Optional;
import org.junit.jupiter.api.Test;

class OpenLinkActionTest {

    private final Map<String, Link> links = new HashMap<>(Map.of("abc123", new Link("abc123", "https://example.com/", 0)));
    private final LinkDal fakeDal = new LinkDal(null) {
        @Override
        public Optional<Link> findByCode(String code) {
            return Optional.ofNullable(links.get(code));
        }

        @Override
        public void addClick(String code) {
            links.computeIfPresent(code, (key, link) -> new Link(link.code(), link.url(), link.clicks() + 1));
        }
    };
    private final OpenLinkAction openLink = new OpenLinkAction(fakeDal);

    @Test
    void returnsTheUrlAndCountsTheClick() {
        assertThat(openLink.run("abc123")).isEqualTo("https://example.com/");
        assertThat(links.get("abc123").clicks()).isEqualTo(1);
    }

    @Test
    void anUnknownCodeIsNotFound() {
        assertThatThrownBy(() -> openLink.run("nope")).isInstanceOf(NotFound.class);
    }
}
