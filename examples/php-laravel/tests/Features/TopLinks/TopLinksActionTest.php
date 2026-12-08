<?php

namespace Tests\Features\TopLinks;

use App\Features\TopLinks\Db\TopLinksQuery;
use App\Features\TopLinks\TopLinksAction;
use PHPUnit\Framework\TestCase;

final class TopLinksActionTest extends TestCase
{
    public function test_passes_the_limit_to_the_query(): void
    {
        $query = $this->fakeQuery();
        (new TopLinksAction($query))(5);

        $this->assertSame(5, $query->limit);
    }

    public function test_clamps_the_limit_to_one_through_ten(): void
    {
        $query = $this->fakeQuery();
        $topLinks = new TopLinksAction($query);

        $topLinks(0);
        $this->assertSame(1, $query->limit);
        $topLinks(99);
        $this->assertSame(10, $query->limit);
    }

    private function fakeQuery(): TopLinksQuery
    {
        return new class extends TopLinksQuery
        {
            public ?int $limit = null;

            public function __construct() {}

            public function __invoke(int $limit): array
            {
                $this->limit = $limit;

                return [];
            }
        };
    }
}
