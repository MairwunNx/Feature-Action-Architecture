package com.example.faa.shared.infra

import org.springframework.boot.context.properties.ConfigurationProperties

/** The port and the database live in application.properties, the base URL of short links here. */
@ConfigurationProperties("faa")
data class Config(val baseUrl: String)
