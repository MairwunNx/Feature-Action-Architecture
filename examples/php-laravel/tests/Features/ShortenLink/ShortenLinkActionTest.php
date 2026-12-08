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
        $this->config = new Config(8000, 'https://s.example', ':memory:');
    }

    public function test_saves_the_url_under_a_new_code(): void
    {
        $linkDal = $this->createMock(LinkDal::class);
        $linkDal->expects($this->once())->method('create')
            ->with('abc123', 'https://example.com/a/long/path')
            ->willReturn(new Link('abc123', 'https://example.com/a/long/path'));
        $shortenLink = new ShortenLinkAction($linkDal, $this->fixedCode('abc123'), $this->config);

        $this->assertSame(['code' => 'abc123', 'shortUrl' => 'https://s.example/abc123'], $shortenLink('https://example.com/a/long/path'));
    }

    public function test_refuses_anything_but_http_and_https(): void
    {
        $shortenLink = new ShortenLinkAction($this->createStub(LinkDal::class), $this->fixedCode('abc123'), $this->config);

        $this->expectException(InvalidInput::class);
        $shortenLink('javascript:alert(1)');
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
