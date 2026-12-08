package com.example.faa.app

import com.example.faa.shared.infra.Config
import com.example.faa.shared.lib.NewCode
import com.example.faa.shared.lib.randomCode
import org.springframework.boot.autoconfigure.SpringBootApplication
import org.springframework.boot.context.properties.EnableConfigurationProperties
import org.springframework.boot.runApplication
import org.springframework.context.annotation.Bean

/** Scans every layer and wires them by constructor injection. */
@SpringBootApplication(scanBasePackages = ["com.example.faa"])
@EnableConfigurationProperties(Config::class)
class Main {
    @Bean
    fun newCode(): NewCode = NewCode { randomCode() }
}

fun main(args: Array<String>) {
    runApplication<Main>(*args)
}
