<?php

namespace App\Services;

use App\Models\Mock;
use App\Models\Topic;
use App\Support\Exams;
use Illuminate\Support\Str;
use RuntimeException;

/**
 * Loads content/{section}/*.md into `topics` and mocks/*.md into `mocks`. Adding a file = adding a topic.
 */
class ContentImporter
{
    public function __construct(private ContentParser $parser) {}

    public function importTopics(): int
    {
        $sections = collect(config('tutor.sections'))->pluck('slug');
        $seen = [];

        foreach (glob(config('tutor.content_path').'/*/*.md') as $file) {
            $section = basename(dirname($file));
            if (! $sections->contains($section)) {
                throw new RuntimeException("Unknown section folder '{$section}' for {$file}");
            }
            $parsed = $this->parser->parseFile($file);
            $meta = $parsed['meta'];
            $slug = preg_replace('/^\d+-/', '', basename($file, '.md'));

            $english = config('tutor.content_en_path')."/{$section}/".basename($file);

            $topic = Topic::updateOrCreate(
                ['section' => $section, 'slug' => $slug],
                [
                    'order' => (int) ($meta['order'] ?? 0),
                    'title_gu' => $meta['title_gu'] ?? $slug,
                    'title_en' => $meta['title_en'] ?? Str::headline($slug),
                    'marks_weight' => (int) ($meta['marks_weight'] ?? 0),
                    'body_html' => $parsed['html'],
                    'body_html_en' => is_file($english) ? $this->parser->parseFile($english)['html'] : null,
                    'mcqs' => $parsed['mcqs'],
                ],
            );
            $seen[] = $topic->id;
        }

        Topic::whereNotIn('id', $seen)->delete();

        return count($seen);
    }

    public function importMocks(): int
    {
        $seen = [];
        foreach (glob(config('tutor.mocks_path').'/mock-*.md') as $file) {
            $parsed = $this->parser->parseFile($file);
            $exam = $parsed['meta']['exam'] ?? array_key_first(config('tutor.exams'));
            $examSections = Exams::sections($exam)->pluck('slug');
            if (! Exams::get($exam)) {
                throw new RuntimeException("Unknown exam '{$exam}' in {$file}");
            }
            foreach ($parsed['mcqs'] as $i => $q) {
                if (empty($q['section'])) {
                    throw new RuntimeException("Mock question ".($i + 1)." in {$file} needs a 'section'");
                }
                if (! $examSections->contains($q['section'])) {
                    throw new RuntimeException("Mock question ".($i + 1)." in {$file}: section '{$q['section']}' is not in exam '{$exam}'");
                }
            }
            // Older prelim papers use other words here (their theme); only 'section' makes a part-only test.
            $scope = ($parsed['meta']['scope'] ?? '') === 'section' ? 'section' : 'full';
            $mock = Mock::updateOrCreate(
                ['slug' => basename($file, '.md')],
                [
                    'exam' => $exam,
                    'scope' => $scope,
                    'title' => $parsed['meta']['title'] ?? basename($file, '.md'),
                    'minutes' => (int) ($parsed['meta']['minutes'] ?? 120),
                    'questions' => $parsed['mcqs'],
                ],
            );
            $seen[] = $mock->id;
        }
        Mock::whereNotIn('id', $seen)->delete();

        return count($seen);
    }
}
