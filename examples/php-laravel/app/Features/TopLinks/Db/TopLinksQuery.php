<?php

namespace App\Features\TopLinks\Db;

use App\Entities\Link\Link;
use Illuminate\Database\ConnectionInterface;

/** Only this feature ranks links, so the query lives here and not in the entity. */
final readonly class TopLinksQuery
{
    public function __construct(private ConnectionInterface $db) {}

    /** @return list<Link> */
    public function __invoke(int $limit): array
    {
        return $this->db->table('links')
            ->where('clicks', '>', 0)
            ->orderByDesc('clicks')
            ->orderBy('code')
            ->limit($limit)
            ->get()
            ->map(Link::fromRow(...))
            ->all();
    }
}
