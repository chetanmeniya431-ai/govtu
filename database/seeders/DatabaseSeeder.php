<?php

namespace Database\Seeders;

use App\Services\ContentImporter;
use App\Support\CurrentUser;
use Illuminate\Database\Seeder;

class DatabaseSeeder extends Seeder
{
    public function run(ContentImporter $importer): void
    {
        CurrentUser::get(); // demo user
        $importer->importTopics();
        $importer->importMocks();
    }
}
