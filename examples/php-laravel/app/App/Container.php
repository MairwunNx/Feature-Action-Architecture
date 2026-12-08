<?php

namespace App\App;

use App\Shared\Infra\Config;
use App\Shared\Infra\Db;
use Illuminate\Database\ConnectionInterface;
use Illuminate\Support\ServiceProvider;

/** Wires the shared layer. Entities, actions, and handlers are concrete classes, so the container builds them from their constructors. */
final class Container extends ServiceProvider
{
    public function register(): void
    {
        $this->app->singleton(Config::class, Config::fromEnv(...));
        $this->app->singleton(ConnectionInterface::class, fn ($app) => Db::open($app->make(Config::class)));
    }
}
