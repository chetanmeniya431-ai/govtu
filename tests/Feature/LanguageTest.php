<?php

namespace Tests\Feature;

use App\Models\Topic;
use App\Support\Lang;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Collection;
use Tests\TestCase;

/** Part B of the Technical Assistant exam can be read in Gujarati or English; everything else is Gujarati only. */
class LanguageTest extends TestCase
{
    use RefreshDatabase;

    protected $seed = true;

    private const GUJARATI = '/[\x{0A80}-\x{0AFF}]/u';

    /** @return Collection<int, string> */
    private function bilingualSections(): Collection
    {
        return collect(config('tutor.sections'))->filter(fn ($s) => Lang::bilingual($s))->pluck('slug')->values();
    }

    public function test_every_bilingual_page_has_a_complete_english_version(): void
    {
        $sections = $this->bilingualSections();
        $this->assertCount(13, $sections);

        foreach ($sections as $section) {
            foreach (Topic::where('section', $section)->get() as $topic) {
                $page = "{$section}/{$topic->slug}";
                $this->assertNotEmpty($topic->body_html_en, "{$page} has no English version");
                $this->assertDoesNotMatchRegularExpression(self::GUJARATI, $topic->title_en.$topic->body_html_en, "{$page} still has Gujarati text");
                foreach (['<h2', '<table', '<tr', '<svg', '<pre', '<li'] as $tag) {
                    $this->assertSame(substr_count($topic->body_html, $tag), substr_count($topic->body_html_en, $tag), "{$page}: different number of {$tag}> in English");
                }
            }
            $revision = config('tutor.content_en_path')."/revision-{$section}.md";
            $this->assertFileExists($revision);
            $this->assertDoesNotMatchRegularExpression(self::GUJARATI, file_get_contents($revision), "revision-{$section} still has Gujarati text");
        }
    }

    public function test_no_english_file_is_left_without_a_gujarati_page(): void
    {
        $root = config('tutor.content_en_path');
        foreach ([...glob("{$root}/*.md"), ...glob("{$root}/*/*.md")] as $file) {
            $this->assertFileExists(config('tutor.content_path').substr($file, strlen($root)));
        }
    }

    public function test_switch_changes_part_b_and_leaves_the_rest_gujarati(): void
    {
        $this->from('/ta-networks/vpn')->get('/language/en')->assertRedirect('/ta-networks/vpn')->assertCookie(Lang::COOKIE, 'en');
        $this->get('/language/fr')->assertNotFound();

        $this->get('/ta-networks/vpn')->assertOk()->assertSee('આ શું છે?')->assertDontSee('What is it?');

        $english = $this->withCookie(Lang::COOKIE, 'en');
        $english->get('/ta-networks/vpn')->assertOk()->assertSee('What is it?')->assertDontSee('આ શું છે?');
        $english->get('/revision/ta-networks')->assertOk()->assertSee('The main points and tricks');
        $english->get('/exam/ta')->assertOk()->assertSee('Part B (Technical)');

        foreach (['ta-maths', 'maths'] as $section) { // Part A and the older exam
            $topic = Topic::where('section', $section)->where('order', '>', 0)->orderBy('order')->firstOrFail();
            $english->get($topic->url())->assertOk()->assertSee($topic->title_gu)->assertDontSee('What is it?');
        }
    }
}
