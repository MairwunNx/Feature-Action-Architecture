<?php

namespace Tests\App;

use Illuminate\Foundation\Testing\TestCase;

final class AppTest extends TestCase
{
    public function test_a_short_link_redirects_and_shows_up_in_the_top(): void
    {
        $code = $this->postJson('/links', ['url' => 'https://example.com/'])->assertCreated()->json('code');

        $this->get("/{$code}")->assertStatus(302)->assertHeader('Location', 'https://example.com/');

        $this->getJson('/links/top')->assertOk()->assertExactJson([['code' => $code, 'url' => 'https://example.com/', 'clicks' => 1]]);
    }

    public function test_an_unknown_code_answers_404(): void
    {
        $this->getJson('/nope')->assertNotFound();
    }

    public function test_a_limit_that_is_not_an_integer_answers_400(): void
    {
        $this->getJson('/links/top?limit=abc')->assertBadRequest()->assertJsonStructure(['error']);
    }

    public function test_a_body_that_is_not_json_answers_400(): void
    {
        $this->call('POST', '/links', server: ['CONTENT_TYPE' => 'application/json'], content: 'not json')
            ->assertBadRequest()->assertJsonStructure(['error']);
    }
}
