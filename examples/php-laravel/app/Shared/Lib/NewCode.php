<?php

namespace App\Shared\Lib;

/** A random short code, such as “k3x9q2”. */
class NewCode
{
    private const string ALPHABET = 'abcdefghijkmnpqrstuvwxyz23456789';

    public function __invoke(int $length = 6): string
    {
        $code = '';
        for ($i = 0; $i < $length; $i++) {
            $code .= self::ALPHABET[random_int(0, strlen(self::ALPHABET) - 1)];
        }

        return $code;
    }
}
