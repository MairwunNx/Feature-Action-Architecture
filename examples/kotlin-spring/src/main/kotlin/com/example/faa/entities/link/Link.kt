package com.example.faa.entities.link

import org.springframework.jdbc.core.simple.JdbcClient

data class Link(val code: String, val url: String, val clicks: Int)

internal fun migrateLinks(jdbc: JdbcClient) {
    jdbc.sql("CREATE TABLE IF NOT EXISTS links (code TEXT PRIMARY KEY, url TEXT NOT NULL, clicks INTEGER NOT NULL DEFAULT 0)").update()
}
