<?php

namespace App\Console\Commands;

use App\Services\ContentImporter;
use Illuminate\Console\Command;

class ImportContent extends Command
{
    protected $signature = 'tutor:import';

    protected $description = 'Load topic files from content/ and mock papers from mocks/ into the database';

    public function handle(ContentImporter $importer): int
    {
        $this->info('Topics: '.$importer->importTopics());
        $this->info('Mocks: '.$importer->importMocks());

        return self::SUCCESS;
    }
}
