<?php

namespace App\Features\OpenLink\Api;

use App\Features\OpenLink\OpenLinkAction;
use Illuminate\Http\RedirectResponse;

final readonly class OpenLinkHandler
{
    public function __construct(private OpenLinkAction $openLink) {}

    public function __invoke(string $code): RedirectResponse
    {
        return redirect()->away(($this->openLink)($code), 302);
    }
}
