package com.example.faa.shared.lib

import java.security.SecureRandom

private const val ALPHABET = "abcdefghijkmnpqrstuvwxyz23456789"
private val random = SecureRandom()

/** Makes a short code. The shorten action takes it as a dependency, so a test can fix the code. */
fun interface NewCode {
    operator fun invoke(): String
}

/** A random short code, such as "k3x9q2". */
fun randomCode(length: Int = 6): String = (1..length).map { ALPHABET[random.nextInt(ALPHABET.length)] }.joinToString("")
