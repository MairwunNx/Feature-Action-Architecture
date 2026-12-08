<?php

namespace Tests\Features\OpenLink;

use App\Entities\Link\Link;
use App\Entities\Link\LinkDal;
use App\Features\OpenLink\OpenLinkAction;
use App\Shared\Lib\NotFound;
use PHPUnit\Framework\TestCase;

final class OpenLinkActionTest extends TestCase
{
    public function test_returns_the_url_and_counts_the_click(): void
    {
        $linkDal = $this->fakeLinkDal(['abc123' => 'https://example.com/']);
        $openLink = new OpenLinkAction($linkDal);

        $this->assertSame('https://example.com/', $openLink('abc123'));
        $this->assertSame(['abc123'], $linkDal->clicks);
    }

    public function test_an_unknown_code_is_not_found(): void
    {
        $openLink = new OpenLinkAction($this->fakeLinkDal([]));

        $this->expectException(NotFound::class);
        $openLink('nope');
    }

    /** @param array<string, string> $links */
    private function fakeLinkDal(array $links): LinkDal
    {
        return new class($links) extends LinkDal
        {
            /** @var list<string> */
            public array $clicks = [];

            /** @param array<string, string> $links */
            public function __construct(private array $links) {}

            public function findByCode(string $code): ?Link
            {
                return isset($this->links[$code]) ? new Link($code, $this->links[$code]) : null;
            }

            public function addClick(string $code): void
            {
                $this->clicks[] = $code;
            }
        };
    }
}
