package com.example.features.toplinks;

import com.example.entities.link.Link;
import java.util.List;
import org.springframework.stereotype.Component;

/** The most opened links, at most ten. */
@Component
record TopLinksAction(TopLinksQuery topLinksQuery) {

    List<Link> top(int limit) {
        return topLinksQuery.run(Math.clamp(limit, 1, 10));
    }
}
