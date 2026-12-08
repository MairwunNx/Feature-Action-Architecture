<?php

namespace App\Features\OpenLink;

use App\Entities\Link\LinkDal;
use App\Shared\Lib\NotFound;

/** Finds where a short code leads and counts the click. */
final readonly class OpenLinkAction
{
    public function __construct(private LinkDal $linkDal) {}

    public function __invoke(string $code): string
    {
        $link = $this->linkDal->findByCode($code) ?? throw new NotFound("No link {$code}");
        $this->linkDal->addClick($code);

        return $link->url;
    }
}
