package com.example.features.openlink;

import com.example.entities.link.LinkDal;
import com.example.shared.lib.NotFound;
import org.springframework.stereotype.Component;

/** Finds where a short code leads and counts the click. */
@Component
record OpenLinkAction(LinkDal linkDal) {

    String open(String code) {
        var link = linkDal.findByCode(code).orElseThrow(() -> new NotFound("No link " + code));
        linkDal.addClick(code);
        return link.url();
    }
}
