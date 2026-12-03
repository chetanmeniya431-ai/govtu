<?php

namespace App\Services;

use App\Models\Mock;
use App\Models\Topic;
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

            $topic = Topic::updateOrCreate(
                ['section' => $section, 'slug' => $slug],
                [
                    'order' => (int) ($meta['order'] ?? 0),
                    'title_gu' => $meta['title_gu'] ?? $slug,
                    'title_en' => $meta['title_en'] ?? Str::headline($slug),
                    'marks_weight' => (int) ($meta['marks_weight'] ?? 0),
                    'body_html' => $parsed['html'],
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
            foreach ($parsed['mcqs'] as $i => $q) {
                if (empty($q['section'])) {
                    throw new RuntimeException("Mock question ".($i + 1)." in {$file} needs a 'section'");
                }
            }
            $mock = Mock::updateOrCreate(
                ['slug' => basename($file, '.md')],
                [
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
