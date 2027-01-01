<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::table('mock_attempts', function (Blueprint $table) {
            // Result at the moment the time ran out; the reader may go on after that. Null = never ran out.
            $table->decimal('timeout_score', 6, 2)->nullable()->after('section_results');
            $table->json('timeout_results')->nullable()->after('timeout_score');
        });
    }

    public function down(): void
    {
        Schema::table('mock_attempts', fn (Blueprint $table) => $table->dropColumn(['timeout_score', 'timeout_results']));
    }
};
