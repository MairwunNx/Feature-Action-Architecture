<?php

namespace App\Features\ShortenLink\Api;

use App\Features\ShortenLink\ShortenLinkAction;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;

final readonly class ShortenLinkHandler
{
    public function __construct(private ShortenLinkAction $shortenLink) {}

    public function __invoke(Request $request): JsonResponse
    {
        return response()->json(($this->shortenLink)((string) $request->json('url')), 201, [], JSON_UNESCAPED_SLASHES);
    }
}
