<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::create('topics', function (Blueprint $table) {
            $table->id();
            $table->string('section', 32)->index();
            $table->string('slug', 120);
            $table->unsignedSmallInteger('order')->default(0);
            $table->string('title_gu');
            $table->string('title_en');
            $table->unsignedSmallInteger('marks_weight')->default(0);
            $table->longText('body_html');
            $table->json('mcqs');
            $table->timestamps();
            $table->unique(['section', 'slug']);
        });

        Schema::create('topic_scores', function (Blueprint $table) {
            $table->id();
            $table->foreignId('user_id')->constrained()->cascadeOnDelete();
            $table->foreignId('topic_id')->constrained()->cascadeOnDelete();
            $table->json('answers'); // question index => chosen letter
            $table->unsignedSmallInteger('correct')->default(0);
            $table->unsignedSmallInteger('attempted')->default(0);
            $table->timestamps();
            $table->unique(['user_id', 'topic_id']);
        });

        Schema::create('revisions', function (Blueprint $table) {
            $table->id();
            $table->foreignId('user_id')->constrained()->cascadeOnDelete();
            $table->foreignId('topic_id')->constrained()->cascadeOnDelete();
            $table->timestamps();
            $table->unique(['user_id', 'topic_id']);
        });

        Schema::create('mocks', function (Blueprint $table) {
            $table->id();
            $table->string('slug', 120)->unique();
            $table->string('title');
            $table->unsignedSmallInteger('minutes');
            $table->json('questions');
            $table->timestamps();
        });

        Schema::create('mock_attempts', function (Blueprint $table) {
            $table->id();
            $table->foreignId('user_id')->constrained()->cascadeOnDelete();
            $table->foreignId('mock_id')->constrained()->cascadeOnDelete();
            $table->json('answers');
            $table->decimal('score', 6, 2)->nullable();
            $table->json('section_results')->nullable();
            $table->timestamp('started_at');
            $table->timestamp('submitted_at')->nullable();
            $table->timestamps();
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('mock_attempts');
        Schema::dropIfExists('mocks');
        Schema::dropIfExists('revisions');
        Schema::dropIfExists('topic_scores');
        Schema::dropIfExists('topics');
    }
};
