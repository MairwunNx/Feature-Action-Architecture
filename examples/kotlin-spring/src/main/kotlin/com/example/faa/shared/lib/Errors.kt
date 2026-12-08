package com.example.faa.shared.lib

/** The input breaks a business rule. The app answers 400. */
class InvalidInput(message: String) : RuntimeException(message)

/** The thing the client asked for doesn't exist. The app answers 404. */
class NotFound(message: String) : RuntimeException(message)
