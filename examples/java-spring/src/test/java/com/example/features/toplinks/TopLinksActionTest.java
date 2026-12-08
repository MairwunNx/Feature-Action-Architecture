package com.example.features.toplinks;

import static org.assertj.core.api.Assertions.assertThat;

import com.example.entities.link.Link;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

class TopLinksActionTest {

    private final List<Integer> limits = new ArrayList<>();
    private final Link link = new Link("abc123", "https://example.com/", 3);
    private final TopLinksQuery fakeQuery = new TopLinksQuery(null) {
        @Override
        List<Link> run(int limit) {
            limits.add(limit);
            return List.of(link);
        }
    };
    private final TopLinksAction topLinks = new TopLinksAction(fakeQuery);

    @Test
    void returnsWhatTheQueryFinds() {
        assertThat(topLinks.run(5)).containsExactly(link);
        assertThat(limits).containsExactly(5);
    }

    @Test
    void clampsTheLimitToOneThroughTen() {
        topLinks.run(0);
        topLinks.run(50);
        assertThat(limits).containsExactly(1, 10);
    }
}
