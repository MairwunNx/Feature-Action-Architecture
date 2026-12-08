<?php

namespace App\App;

use App\Features\OpenLink\Api\OpenLinkHandler;
use App\Features\ShortenLink\Api\ShortenLinkHandler;
use App\Features\TopLinks\Api\TopLinksHandler;
use App\Shared\Lib\InvalidInput;
use App\Shared\Lib\NotFound;
use Illuminate\Foundation\Configuration\Exceptions;
use Illuminate\Support\Facades\Route;

final class Server
{
    public static function routes(): void
    {
        Route::post('/links', ShortenLinkHandler::class);
        Route::get('/links/top', TopLinksHandler::class);
        Route::get('/{code}', OpenLinkHandler::class);
    }

    /** The one place where the two shared errors become HTTP codes. */
    public static function errors(Exceptions $exceptions): void
    {
        $exceptions->dontReport([InvalidInput::class, NotFound::class]);
        $exceptions->render(fn (InvalidInput $e) => response()->json(['error' => $e->getMessage()], 400));
        $exceptions->render(fn (NotFound $e) => response()->json(['error' => $e->getMessage()], 404));
    }
}
