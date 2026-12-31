<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /** full = whole paper of the exam, section = practice test of some sections only. */
    public function up(): void
    {
        Schema::table('mocks', function (Blueprint $table) {
            $table->string('scope', 16)->default('full')->after('exam');
        });
    }

    public function down(): void
    {
        Schema::table('mocks', function (Blueprint $table) {
            $table->dropColumn('scope');
        });
    }
};
