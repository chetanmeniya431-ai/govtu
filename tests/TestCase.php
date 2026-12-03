<?php

namespace Tests;

use Illuminate\Foundation\Testing\TestCase as BaseTestCase;
use RuntimeException;

abstract class TestCase extends BaseTestCase
{
    /**
     * Safety guard: tests use RefreshDatabase, which wipes the database.
     * If the config is cached (as the Docker entrypoint does), phpunit's sqlite settings are ignored
     * and the live MySQL database would be wiped. Refuse to run in that case.
     */
    public function createApplication()
    {
        $app = parent::createApplication();

        if ($app['config']->get('database.default') !== 'sqlite') {
            throw new RuntimeException(
                'Tests must run on the in-memory sqlite database. Run `php artisan config:clear` before `php artisan test`.'
            );
        }

        return $app;
    }
}
