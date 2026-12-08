<?php

namespace App\Features\ShortenLink;

use App\Entities\Link\LinkDal;
use App\Shared\Infra\Config;
use App\Shared\Lib\InvalidInput;
use App\Shared\Lib\NewCode;

/** Saves a long URL under a new short code. */
final readonly class ShortenLinkAction
{
    public function __construct(
        private LinkDal $linkDal,
        private NewCode $newCode,
        private Config $config,
    ) {}

    /** @return array{code: string, shortUrl: string} */
    public function __invoke(string $url): array
    {
        if (! filter_var($url, FILTER_VALIDATE_URL) || ! in_array(parse_url($url, PHP_URL_SCHEME), ['http', 'https'], true)) {
            throw new InvalidInput('Only http and https links can be shortened');
        }
        $link = $this->linkDal->create(($this->newCode)(), $url);

        return ['code' => $link->code, 'shortUrl' => "{$this->config->baseUrl}/{$link->code}"];
    }
}
