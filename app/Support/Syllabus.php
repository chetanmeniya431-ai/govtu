<?php

namespace App\Support;

use RuntimeException;
use Symfony\Component\Yaml\Yaml;

/**
 * Official syllabus of an exam: every line from the notice, mapped to the topic pages that cover it.
 */
class Syllabus
{
    /** @return list<array{part: string, section: string, title_en: string, title_gu: string, items: list<array{no: int|string, en: string, gu?: string, pages: list<string>, must?: list<string>}>}> */
    public static function load(string $exam): array
    {
        $file = Exams::get($exam)['syllabus'] ?? null;
        if (! $file) {
            throw new RuntimeException("Exam '{$exam}' has no syllabus file");
        }

        return Yaml::parseFile(config('tutor.content_path').'/'.$file)['groups'];
    }
}
