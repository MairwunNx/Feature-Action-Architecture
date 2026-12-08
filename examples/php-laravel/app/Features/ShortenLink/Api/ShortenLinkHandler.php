<?php

namespace App\Features\ShortenLink\Api;

use App\Features\ShortenLink\ShortenLinkAction;
use App\Shared\Lib\InvalidInput;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;

final readonly class ShortenLinkHandler
{
    public function __construct(private ShortenLinkAction $shortenLink) {}

    public function __invoke(Request $request): JsonResponse
    {
        $url = json_decode($request->getContent(), true)['url'] ?? null;
        if (! is_string($url)) {
            throw new InvalidInput('Send JSON with a string "url"');
        }

        return response()->json(($this->shortenLink)($url), 201, [], JSON_UNESCAPED_SLASHES);
    }
}
