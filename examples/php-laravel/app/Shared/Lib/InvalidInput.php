<?php

namespace App\Shared\Lib;

use RuntimeException;

/** The input breaks a business rule. The app answers 400. */
final class InvalidInput extends RuntimeException {}
