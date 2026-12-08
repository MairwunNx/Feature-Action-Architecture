<?php

namespace App\Features\TopLinks\Api;

use App\Features\TopLinks\TopLinksAction;
use App\Shared\Lib\InvalidInput;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;

final readonly class TopLinksHandler
{
    public function __construct(private TopLinksAction $topLinks) {}

    public function __invoke(Request $request): JsonResponse
    {
        $limit = filter_var($request->query('limit', '10'), FILTER_VALIDATE_INT);
        if ($limit === false) {
            throw new InvalidInput('limit must be an integer');
        }

        return response()->json(($this->topLinks)($limit), 200, [], JSON_UNESCAPED_SLASHES);
    }
}
