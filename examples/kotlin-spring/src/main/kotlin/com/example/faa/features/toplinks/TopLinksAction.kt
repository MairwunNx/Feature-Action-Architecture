package com.example.faa.features.toplinks

import com.example.faa.entities.link.Link
import com.example.faa.features.toplinks.db.TopLinksQuery
import org.springframework.stereotype.Component

/** The most opened links, at most ten. */
@Component
class TopLinksAction internal constructor(private val topLinksQuery: TopLinksQuery) {
    operator fun invoke(limit: Int = 10): List<Link> = topLinksQuery(limit.coerceIn(1, 10))
}
