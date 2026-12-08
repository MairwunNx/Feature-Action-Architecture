package com.example.entities.link;

import java.util.Optional;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Component;

/** Generic CRUD over links, nothing more. */
@Component
public class LinkDal {

    private final JdbcClient jdbc;

    public LinkDal(JdbcClient jdbc) {
        this.jdbc = jdbc;
    }

    public Link create(String code, String url) {
        jdbc.sql("INSERT INTO links (code, url) VALUES (?, ?)").params(code, url).update();
        return new Link(code, url, 0);
    }

    public Optional<Link> findByCode(String code) {
        return jdbc.sql("SELECT code, url, clicks FROM links WHERE code = ?").param(code).query(Link.class).optional();
    }

    public void addClick(String code) {
        jdbc.sql("UPDATE links SET clicks = clicks + 1 WHERE code = ?").param(code).update();
    }
}
