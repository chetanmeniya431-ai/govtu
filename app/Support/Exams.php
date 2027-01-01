<?php

namespace App\Support;

use App\Models\Mock;
use App\Models\MockAttempt;
use Illuminate\Support\Collection;

/**
 * Exam lookups: which exam a section belongs to, its sections, and the exam the reader is in now.
 */
class Exams
{
    public static function all(): Collection
    {
        return collect(config('tutor.exams'));
    }

    public static function get(string $slug): ?array
    {
        $exam = config("tutor.exams.{$slug}");

        return $exam ? ['slug' => $slug] + $exam : null;
    }

    public static function sections(?string $exam = null): Collection
    {
        $sections = collect(config('tutor.sections'));

        return $exam ? $sections->where('exam', $exam)->values() : $sections;
    }

    /** Sections with a last-minute revision page (everything except support sections with 0 marks). */
    public static function revisionSections(string $exam): Collection
    {
        return self::sections($exam)->reject(fn ($s) => $s['marks'] === 0)->values();
    }

    public static function ofSection(string $section): ?string
    {
        return self::sections()->firstWhere('slug', $section)['exam'] ?? null;
    }

    /** The exam of the page being shown; falls back to the last exam the reader opened. */
    public static function current(): string
    {
        $route = request()->route();
        $exam = null;
        if ($route) {
            if ($section = $route->parameter('section')) {
                $exam = self::ofSection($section);
            } elseif (is_string($slug = $route->parameter('exam'))) {
                $exam = self::get($slug) ? $slug : null;
            } elseif ($route->getName() === 'mock' && $slug = $route->parameter('slug')) {
                $exam = Mock::where('slug', $slug)->value('exam');
            } elseif (($mock = $route->parameter('mock')) instanceof Mock) {
                $exam = $mock->exam;
            } elseif ($route->getName() === 'mock-result' && $attempt = $route->parameter('attempt')) {
                $exam = $attempt instanceof MockAttempt ? $attempt->mock?->exam : null;
            }
        }
        if ($exam && request()->hasSession()) {
            session(['exam' => $exam]);
        }

        return $exam ?? (self::get((string) session('exam')) ? session('exam') : array_key_first(config('tutor.exams')));
    }
}
