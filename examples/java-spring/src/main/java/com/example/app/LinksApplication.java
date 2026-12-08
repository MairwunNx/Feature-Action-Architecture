package com.example.app;

import com.example.shared.lib.NewCode;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.context.properties.ConfigurationPropertiesScan;
import org.springframework.context.annotation.Bean;

/** Scans every layer, so each action and DAL gets its dependencies through its constructor. */
@SpringBootApplication(scanBasePackages = "com.example")
@ConfigurationPropertiesScan("com.example")
public class LinksApplication {

    @Bean
    NewCode newCode() {
        return NewCode::random;
    }

    public static void main(String[] args) {
        SpringApplication.run(LinksApplication.class, args);
    }
}
