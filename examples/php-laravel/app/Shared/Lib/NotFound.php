<?php

namespace App\Shared\Lib;

use RuntimeException;

/** The thing the client asked for doesn’t exist. The app answers 404. */
final class NotFound extends RuntimeException {}
