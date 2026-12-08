package com.example.app;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.content;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.header;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import com.jayway.jsonpath.JsonPath;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

@SpringBootTest(properties = {"spring.datasource.url=jdbc:h2:mem:links", "links.base-url=https://s.example"})
@AutoConfigureMockMvc
class LinksApplicationTest {

    @Autowired
    private MockMvc mvc;

    @Test
    void aShortLinkRedirectsAndShowsUpInTheTop() throws Exception {
        var created = mvc.perform(post("/links").contentType(MediaType.APPLICATION_JSON).content("{\"url\": \"https://example.com/\"}"))
            .andExpect(status().isCreated())
            .andReturn();
        String code = JsonPath.read(created.getResponse().getContentAsString(), "$.code");

        mvc.perform(get("/" + code))
            .andExpect(status().isFound())
            .andExpect(header().string("Location", "https://example.com/"));

        mvc.perform(get("/links/top"))
            .andExpect(status().isOk())
            .andExpect(content().json("[{\"code\": \"" + code + "\", \"url\": \"https://example.com/\", \"clicks\": 1}]", true));
    }

    @Test
    void anUnknownCodeAnswers404() throws Exception {
        mvc.perform(get("/nope")).andExpect(status().isNotFound()).andExpect(jsonPath("$.error").exists());
    }

    @Test
    void aLimitThatIsNotAnIntegerAnswers400() throws Exception {
        mvc.perform(get("/links/top?limit=abc")).andExpect(status().isBadRequest()).andExpect(jsonPath("$.error").exists());
    }

    @Test
    void aBodyThatIsNotJsonAnswers400() throws Exception {
        mvc.perform(post("/links").contentType(MediaType.APPLICATION_JSON).content("not json"))
            .andExpect(status().isBadRequest())
            .andExpect(jsonPath("$.error").exists());
    }

    @Test
    void jsonWithoutAUrlAnswers400() throws Exception {
        mvc.perform(post("/links").contentType(MediaType.APPLICATION_JSON).content("{}"))
            .andExpect(status().isBadRequest())
            .andExpect(jsonPath("$.error").exists());
    }
}
