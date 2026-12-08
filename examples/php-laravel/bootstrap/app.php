<?php

use App\App\Container;
use App\App\Server;
use Illuminate\Foundation\Application;

return Application::configure(basePath: dirname(__DIR__))
    ->withProviders([Container::class])
    ->withRouting(using: Server::routes(...))
    ->withExceptions(Server::errors(...))
    ->create();
