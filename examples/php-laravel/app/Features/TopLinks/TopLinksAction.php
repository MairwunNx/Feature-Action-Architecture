<?php

namespace App\Features\TopLinks;

use App\Entities\Link\Link;
use App\Features\TopLinks\Db\TopLinksQuery;

/** The most opened links, at most ten. */
final readonly class TopLinksAction
{
    public function __construct(private TopLinksQuery $topLinksQuery) {}

    /** @return list<Link> */
    public function __invoke(int $limit = 10): array
    {
        return ($this->topLinksQuery)(min(max($limit, 1), 10));
    }
}
