package com.example.faa.entities.link

import org.springframework.jdbc.core.simple.JdbcClient
import org.springframework.stereotype.Repository

/** Generic CRUD over links, nothing more. */
interface LinkDal {
    fun create(code: String, url: String): Link
    fun findByCode(code: String): Link?
    fun addClick(code: String)
}

@Repository
internal class JdbcLinkDal(private val jdbc: JdbcClient) : LinkDal {
    init {
        migrateLinks(jdbc)
    }

    override fun create(code: String, url: String): Link {
        jdbc.sql("INSERT INTO links (code, url) VALUES (?, ?)").params(code, url).update()
        return Link(code, url, 0)
    }

    override fun findByCode(code: String): Link? =
        jdbc.sql("SELECT * FROM links WHERE code = ?").param(code).query(Link::class.java).optional().orElse(null)

    override fun addClick(code: String) {
        jdbc.sql("UPDATE links SET clicks = clicks + 1 WHERE code = ?").param(code).update()
    }
}
