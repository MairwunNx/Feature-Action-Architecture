package com.example.faa.app

import org.hamcrest.Matchers.startsWith
import org.junit.jupiter.api.Test
import org.springframework.beans.factory.annotation.Autowired
import org.springframework.boot.test.context.SpringBootTest
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc
import org.springframework.http.MediaType
import org.springframework.test.json.JsonCompareMode
import org.springframework.test.web.servlet.MockMvc
import org.springframework.test.web.servlet.get
import org.springframework.test.web.servlet.post

@SpringBootTest(properties = ["spring.datasource.url=jdbc:h2:mem:links", "faa.base-url=https://s.example"])
@AutoConfigureMockMvc
class AppTest(@Autowired private val mvc: MockMvc) {
    @Test
    fun `a short link redirects and shows up in the top`() {
        val created = mvc.post("/links") {
            contentType = MediaType.APPLICATION_JSON
            content = """{"url": "https://example.com/"}"""
        }.andExpect {
            status { isCreated() }
            jsonPath("$.shortUrl") { value(startsWith("https://s.example/")) }
        }.andReturn().response.contentAsString
        val code = Regex(""""code":"(\w+)"""").find(created)!!.groupValues[1]

        mvc.get("/$code").andExpect {
            status { isFound() }
            header { string("Location", "https://example.com/") }
        }

        mvc.get("/links/top").andExpect {
            status { isOk() }
            content { json("""[{"code": "$code", "url": "https://example.com/", "clicks": 1}]""", JsonCompareMode.STRICT) }
        }
    }

    @Test
    fun `an unknown code answers 404`() {
        mvc.get("/nope").andExpect {
            status { isNotFound() }
            jsonPath("$.error") { exists() }
        }
    }

    @Test
    fun `a limit that is not an integer answers 400`() {
        mvc.get("/links/top?limit=abc").andExpect {
            status { isBadRequest() }
            jsonPath("$.error") { exists() }
        }
    }

    @Test
    fun `a body that is not JSON answers 400`() {
        mvc.post("/links") {
            contentType = MediaType.APPLICATION_JSON
            content = "not json"
        }.andExpect {
            status { isBadRequest() }
            jsonPath("$.error") { exists() }
        }
    }
}
