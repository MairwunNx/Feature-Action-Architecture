package com.example.shared.infra;

import org.springframework.boot.context.properties.ConfigurationProperties;

/** Where short links point. The port and the database come from application.properties. */
@ConfigurationProperties("links")
public record Config(String baseUrl) {}
