<?php

namespace App\Shared\Infra;

use Illuminate\Database\ConnectionInterface;
use Illuminate\Database\SQLiteConnection;
use PDO;

final class Db
{
    public static function open(Config $config): ConnectionInterface
    {
        return new SQLiteConnection(new PDO("sqlite:{$config->dbPath}"));
    }
}
