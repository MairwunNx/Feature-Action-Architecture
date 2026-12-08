<?php

namespace App\Entities\Link;

use Illuminate\Database\ConnectionInterface;

final readonly class Link
{
    public function __construct(
        public string $code,
        public string $url,
        public int $clicks = 0,
    ) {}

    public static function fromRow(object $row): self
    {
        return new self($row->code, $row->url, $row->clicks);
    }

    public static function migrate(ConnectionInterface $db): void
    {
        $db->statement('CREATE TABLE IF NOT EXISTS links (code TEXT PRIMARY KEY, url TEXT NOT NULL, clicks INTEGER NOT NULL DEFAULT 0)');
    }
}
