<?php

namespace App\App;

use App\Entities\Link\Link;
use App\Shared\Infra\Config;
use App\Shared\Infra\Db;
use Illuminate\Database\ConnectionInterface;
use Illuminate\Support\ServiceProvider;

/**
 * Wires the shared layer and creates the table once, when it opens the database.
 * Entities, actions, and handlers are concrete classes, so the container builds them from their constructors.
 */
final class Container extends ServiceProvider
{
    public function register(): void
    {
        $this->app->singleton(Config::class, Config::fromEnv(...));
        $this->app->singleton(ConnectionInterface::class, fn ($app) => tap(Db::open($app->make(Config::class)), Link::migrate(...)));
    }
}
