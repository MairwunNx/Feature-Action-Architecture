package com.example.faa.app

import com.example.faa.shared.infra.Config
import com.example.faa.shared.lib.NewCode
import com.example.faa.shared.lib.randomCode
import com.example.faa.entities.link.migrateLinks
import org.springframework.beans.factory.InitializingBean
import org.springframework.boot.autoconfigure.SpringBootApplication
import org.springframework.boot.context.properties.EnableConfigurationProperties
import org.springframework.boot.runApplication
import org.springframework.context.annotation.Bean
import org.springframework.jdbc.core.simple.JdbcClient

/** Scans every layer and wires them by constructor injection. */
@SpringBootApplication(scanBasePackages = ["com.example.faa"])
@EnableConfigurationProperties(Config::class)
class Main {
    @Bean
    fun newCode(): NewCode = NewCode { randomCode() }

    /** Creates the table while Spring builds the context, before the server takes requests. */
    @Bean
    fun migrate(jdbc: JdbcClient) = InitializingBean { migrateLinks(jdbc) }
}

fun main(args: Array<String>) {
    runApplication<Main>(*args)
}
