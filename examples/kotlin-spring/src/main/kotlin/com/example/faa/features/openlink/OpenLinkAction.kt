package com.example.faa.features.openlink

import com.example.faa.entities.link.LinkDal
import com.example.faa.shared.lib.NotFound
import org.springframework.stereotype.Component

/** Finds where a short code leads and counts the click. */
@Component
class OpenLinkAction(private val linkDal: LinkDal) {
    operator fun invoke(code: String): String {
        val link = linkDal.findByCode(code) ?: throw NotFound("No link $code")
        linkDal.addClick(code)
        return link.url
    }
}
