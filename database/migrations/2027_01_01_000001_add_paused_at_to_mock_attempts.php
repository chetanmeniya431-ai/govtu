<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::table('mock_attempts', function (Blueprint $table) {
            $table->timestamp('paused_at')->nullable()->after('started_at');
        });
    }

    public function down(): void
    {
        Schema::table('mock_attempts', fn (Blueprint $table) => $table->dropColumn('paused_at'));
    }
};
