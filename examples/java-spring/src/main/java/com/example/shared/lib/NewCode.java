package com.example.shared.lib;

import java.security.SecureRandom;

/** Makes a new short code. Actions take it as a dependency, so a test can fix the code. */
@FunctionalInterface
public interface NewCode {

    String next();

    /** A random short code, such as "k3x9q2". */
    static String random() {
        var alphabet = "abcdefghijkmnpqrstuvwxyz23456789";
        var random = new SecureRandom();
        var code = new StringBuilder();
        for (var i = 0; i < 6; i++) code.append(alphabet.charAt(random.nextInt(alphabet.length())));
        return code.toString();
    }
}
