<?php

namespace App\Services;

use League\CommonMark\GithubFlavoredMarkdownConverter;
use RuntimeException;
use Symfony\Component\Yaml\Yaml;

/**
 * Parses a content Markdown file: YAML front matter, ```mcq blocks (YAML lists) and the Markdown body.
 */
class ContentParser
{
    public function parseFile(string $path): array
    {
        $raw = file_get_contents($path);

        if (! preg_match('/\A---\R(.*?)\R---\R(.*)\z/s', $raw, $m)) {
            throw new RuntimeException("Missing front matter in {$path}");
        }

        $meta = Yaml::parse($m[1]) ?? [];
        $body = $m[2];

        $mcqs = [];
        $body = preg_replace_callback('/^```mcq\R(.*?)\R```\R?/ms', function ($b) use (&$mcqs, $path) {
            foreach (Yaml::parse($b[1]) ?? [] as $q) {
                $mcqs[] = $this->validateMcq($q, $path);
            }

            return '';
        }, $body);

        return [
            'meta' => $meta,
            'mcqs' => $mcqs,
            'markdown' => trim($body),
            'html' => $this->toHtml($body),
        ];
    }

    public function toHtml(string $markdown): string
    {
        // Content files are written by us (trusted), so inline SVG diagrams are allowed.
        $converter = new GithubFlavoredMarkdownConverter([
            'html_input' => 'allow',
            'allow_unsafe_links' => false,
        ]);

        return (string) $converter->convert($markdown);
    }

    private function validateMcq(array $q, string $path): array
    {
        foreach (['question', 'options', 'answer'] as $key) {
            if (! isset($q[$key])) {
                throw new RuntimeException("MCQ missing '{$key}' in {$path}: ".json_encode($q, JSON_UNESCAPED_UNICODE));
            }
        }
        if (count($q['options']) !== 4 || ! in_array($q['answer'], ['A', 'B', 'C', 'D'], true)) {
            throw new RuntimeException("MCQ needs 4 options and answer A–D in {$path}: {$q['question']}");
        }
        $q['options'] = array_map('strval', $q['options']);
        $q['reason'] = $q['reason'] ?? '';

        return $q;
    }
}
