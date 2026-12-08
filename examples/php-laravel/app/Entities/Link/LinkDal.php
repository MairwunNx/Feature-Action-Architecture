<?php

namespace App\Entities\Link;

use Illuminate\Database\ConnectionInterface;

/** Generic CRUD over links, nothing more. */
class LinkDal
{
    public function __construct(private ConnectionInterface $db)
    {
        Link::migrate($db);
    }

    public function create(string $code, string $url): Link
    {
        $this->db->table('links')->insert(['code' => $code, 'url' => $url]);

        return new Link($code, $url);
    }

    public function findByCode(string $code): ?Link
    {
        $row = $this->db->table('links')->where('code', $code)->first();

        return $row ? Link::fromRow($row) : null;
    }

    public function addClick(string $code): void
    {
        $this->db->table('links')->where('code', $code)->increment('clicks');
    }
}
