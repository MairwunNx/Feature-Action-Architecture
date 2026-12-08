<?php

namespace Tests\Features\ShortenLink;

use App\Entities\Link\Link;
use App\Entities\Link\LinkDal;
use App\Features\ShortenLink\ShortenLinkAction;
use App\Shared\Infra\Config;
use App\Shared\Lib\InvalidInput;
use App\Shared\Lib\NewCode;
use PHPUnit\Framework\TestCase;

final class ShortenLinkActionTest extends TestCase
{
    private Config $config;

    protected function setUp(): void
    {
        $this->config = new Config(3000, 'https://s.example', ':memory:');
    }

    public function test_saves_the_url_under_a_new_code(): void
    {
        $linkDal = $this->fakeLinkDal();
        $shortenLink = new ShortenLinkAction($linkDal, $this->fixedCode('abc123'), $this->config);

        $this->assertSame(['code' => 'abc123', 'shortUrl' => 'https://s.example/abc123'], $shortenLink('https://example.com/a/long/path'));
        $this->assertSame(['abc123' => 'https://example.com/a/long/path'], $linkDal->saved);
    }

    public function test_refuses_anything_but_http_and_https(): void
    {
        $shortenLink = new ShortenLinkAction($this->fakeLinkDal(), $this->fixedCode('abc123'), $this->config);

        $this->expectException(InvalidInput::class);
        $shortenLink('javascript:alert(1)');
    }

    private function fakeLinkDal(): LinkDal
    {
        return new class extends LinkDal
        {
            /** @var array<string, string> */
            public array $saved = [];

            public function __construct() {}

            public function create(string $code, string $url): Link
            {
                $this->saved[$code] = $url;

                return new Link($code, $url);
            }
        };
    }

    private function fixedCode(string $code): NewCode
    {
        return new class($code) extends NewCode
        {
            public function __construct(private string $code) {}

            public function __invoke(int $length = 6): string
            {
                return $this->code;
            }
        };
    }
}
