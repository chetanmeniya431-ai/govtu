<?php

namespace App\Support;

use App\Models\User;

/**
 * Single-user personal site: progress is stored against the seeded demo user.
 */
class CurrentUser
{
    public static function get(): User
    {
        return User::firstOrCreate(
            ['email' => config('tutor.demo_user.email')],
            ['name' => config('tutor.demo_user.name'), 'password' => bcrypt(str()->random(40))],
        );
    }
}
