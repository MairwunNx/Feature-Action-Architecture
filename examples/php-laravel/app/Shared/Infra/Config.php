<?php

namespace App\Shared\Infra;

final readonly class Config
{
    public function __construct(
        public int $port,
        public string $baseUrl,
        public string $dbPath,
    ) {}

    public static function fromEnv(): self
    {
        $port = (int) env('SERVER_PORT', 8000);

        return new self($port, env('BASE_URL', "http://localhost:{$port}"), env('DB_PATH', base_path('links.sqlite')));
    }
}
