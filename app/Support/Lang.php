<?php

namespace App\Support;

/**
 * Reading language. Only sections in a part marked `bilingual` (config/tutor.php) can be read in English;
 * everything else is always Gujarati. The choice is kept in a cookie.
 */
class Lang
{
    public const COOKIE = 'read_lang';

    public const ALL = ['gu' => 'ગુજરાતી', 'en' => 'English'];

    public static function chosen(): string
    {
        return request()->cookie(self::COOKIE) === 'en' ? 'en' : 'gu';
    }

    public static function bilingual(?array $section): bool
    {
        return (bool) config("tutor.exams.{$section['exam']}.parts.".($section['part'] ?? '-').'.bilingual', false);
    }

    /** Language to show a section (an entry of tutor.sections) in. */
    public static function of(array $section): string
    {
        return self::bilingual($section) ? self::chosen() : 'gu';
    }

    /** Title of a section, part or topic in the language of its section. */
    public static function title(mixed $item, string $lang): string
    {
        return $lang === 'en' ? $item['title_en'] : $item['title_gu'];
    }
}
