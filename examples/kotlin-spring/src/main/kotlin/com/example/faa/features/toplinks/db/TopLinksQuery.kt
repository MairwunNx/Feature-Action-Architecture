package com.example.faa.features.toplinks.db

import com.example.faa.entities.link.Link
import org.springframework.jdbc.core.simple.JdbcClient
import org.springframework.stereotype.Component

/** Only this feature ranks links, so the query lives here and not in the entity. */
internal fun interface TopLinksQuery {
    operator fun invoke(limit: Int): List<Link>
}

@Component
internal class JdbcTopLinksQuery(private val jdbc: JdbcClient) : TopLinksQuery {
    override fun invoke(limit: Int): List<Link> =
        jdbc.sql("SELECT * FROM links WHERE clicks > 0 ORDER BY clicks DESC, code LIMIT ?").param(limit).query(Link::class.java).list().filterNotNull()
}
