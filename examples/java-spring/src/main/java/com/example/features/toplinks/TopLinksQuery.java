package com.example.features.toplinks;

import com.example.entities.link.Link;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Component;

/** Only this feature ranks links, so the query lives here and not in the entity. */
@Component
record TopLinksQuery(JdbcClient jdbc) {

    List<Link> run(int limit) {
        return jdbc.sql("SELECT code, url, clicks FROM links WHERE clicks > 0 ORDER BY clicks DESC, code LIMIT ?")
            .param(limit)
            .query(Link.class)
            .list();
    }
}
