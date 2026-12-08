<?php

namespace App\Features\TopLinks\Api;

use App\Features\TopLinks\TopLinksAction;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;

final readonly class TopLinksHandler
{
    public function __construct(private TopLinksAction $topLinks) {}

    public function __invoke(Request $request): JsonResponse
    {
        return response()->json(($this->topLinks)($request->integer('limit', 10)), 200, [], JSON_UNESCAPED_SLASHES);
    }
}
