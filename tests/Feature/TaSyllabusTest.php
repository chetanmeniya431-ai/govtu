<?php

namespace Tests\Feature;

use App\Livewire\MockTest;
use App\Models\Mock;
use App\Models\MockAttempt;
use App\Models\Topic;
use App\Support\Syllabus;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Livewire\Livewire;
use Tests\TestCase;

/** Technical Assistant exam (Advt 456): the notice syllabus, revision pages and full mock papers. */
class TaSyllabusTest extends TestCase
{
    use RefreshDatabase;

    protected $seed = true;

    /** @return list<string> */
    private function taSections(): array
    {
        return collect(config('tutor.sections'))->where('exam', 'ta')->pluck('slug')->values()->all();
    }

    public function test_every_syllabus_line_has_pages_that_contain_its_key_words(): void
    {
        $lines = 0;
        foreach (Syllabus::load('ta') as $group) {
            foreach ($group['items'] as $item) {
                $lines++;
                $this->assertNotEmpty($item['pages'], $item['en'].' has no page');
                $text = '';
                foreach ($item['pages'] as $page) {
                    [$section, $slug] = explode('/', $page);
                    $topic = Topic::where(compact('section', 'slug'))->first();
                    $this->assertNotNull($topic, "{$item['en']}: page {$page} does not exist");
                    $text .= ' '.$topic->title_gu.' '.$topic->title_en.' '.html_entity_decode(strip_tags($topic->body_html));
                }
                foreach ($item['must'] ?? [] as $word) {
                    $this->assertTrue(mb_stripos($text, (string) $word) !== false, "{$item['en']}: '{$word}' not found on its pages");
                }
            }
        }
        $this->assertGreaterThan(100, $lines);
    }

    public function test_revision_pages_link_every_topic(): void
    {
        foreach ($this->taSections() as $section) {
            if ($section === 'ta-strategy') {
                continue;
            }
            $res = $this->get('/revision/'.$section)->assertOk();
            foreach (Topic::where('section', $section)->where('order', '>', 0)->get() as $t) {
                $res->assertSee('href="'.$t->url().'"', false);
            }
        }
    }

    public function test_formula_page_is_linked_and_its_links_work(): void
    {
        $this->get('/exam/ta')->assertOk()->assertSee(route('formulas', 'ta'));
        $html = $this->get('/exam/ta/formulas')->assertOk()->getContent();
        $markdown = file_get_contents(config('tutor.content_path').'/ta-formulas.md');
        preg_match_all('~\]\(/([a-z-]+)/([a-z0-9-]+)\)~', $markdown, $links, PREG_SET_ORDER);
        $this->assertGreaterThan(30, count($links));
        foreach ($links as [, $section, $slug]) {
            $this->assertContains($section, ['ta-maths', 'ta-reasoning']);
            $this->assertTrue(Topic::where(['section' => $section, 'slug' => $slug])->exists(), "{$section}/{$slug}");
            $this->assertStringContainsString("/{$section}/{$slug}\"", $html);
        }
        $this->get('/exam/prelim/formulas')->assertNotFound();
    }

    public function test_full_papers_follow_the_notice_and_link_to_real_pages(): void
    {
        $mocks = Mock::where(['exam' => 'ta', 'scope' => 'full'])->get();
        $this->assertCount(25, $mocks);
        $seen = [];
        $topics = [];
        $partA = ['ta-reasoning' => 30, 'ta-maths' => 30, 'ta-constitution' => 10, 'ta-current-affairs' => 10, 'ta-comprehension' => 10];
        foreach ($mocks as $mock) {
            $q = collect($mock->questions);
            $this->assertCount(210, $q, $mock->slug);
            $this->assertSame(180, (int) $mock->minutes, $mock->slug);
            foreach ($partA as $section => $n) {
                $this->assertSame($n, $q->where('section', $section)->count(), "{$mock->slug} {$section}");
            }
            foreach ($q as $i => $x) {
                [$section, $slug] = explode('/', $x['topic']);
                $this->assertTrue(Topic::where(compact('section', 'slug'))->exists(), "{$mock->slug} Q".($i + 1).": {$x['topic']}");
                $this->assertCount(4, array_unique($x['options']), "{$mock->slug} Q".($i + 1).' has repeated options');
                $topics[$x['topic']] = ($topics[$x['topic']] ?? 0) + 1;
                if ($mock->slug > 'mock-ta-05') {
                    $options = $x['options'];
                    sort($options);
                    $key = json_encode([$x['question'], $x['figure'] ?? '', $options]);
                    $this->assertArrayNotHasKey($key, $seen, "{$mock->slug} Q".($i + 1).' is a repeat');
                    $seen[$key] = true;
                }
            }
        }
        foreach (Topic::where('section', 'like', 'ta-%')->where('section', '!=', 'ta-strategy')->where('order', '>', 0)->get() as $t) {
            $this->assertGreaterThanOrEqual(3, $topics["{$t->section}/{$t->slug}"] ?? 0, "{$t->section}/{$t->slug}");
        }
    }

    public function test_reasoning_and_maths_tests_cover_every_topic_at_least_three_times(): void
    {
        $mocks = Mock::where(['exam' => 'ta', 'scope' => 'section'])->get();
        $this->assertCount(25, $mocks);
        $seen = [];
        $topics = [];
        foreach ($mocks as $mock) {
            $q = collect($mock->questions);
            $this->assertSame(['ta-reasoning' => 30, 'ta-maths' => 30], $q->countBy('section')->all(), $mock->slug);
            foreach ($q as $i => $x) {
                $this->assertCount(4, array_unique($x['options']), "{$mock->slug} Q".($i + 1));
                $options = $x['options'];
                sort($options);
                $key = json_encode([$x['question'], $x['figure'] ?? '', $options]);
                $this->assertArrayNotHasKey($key, $seen, "{$mock->slug} Q".($i + 1).' is a repeat');
                $seen[$key] = true;
                $topics[$x['topic']] = ($topics[$x['topic']] ?? 0) + 1;
            }
        }
        foreach (Topic::whereIn('section', ['ta-reasoning', 'ta-maths'])->where('order', '>', 0)->get() as $t) {
            $this->assertGreaterThanOrEqual(3, $topics["{$t->section}/{$t->slug}"] ?? 0, "{$t->section}/{$t->slug}");
        }
    }

    public function test_each_exam_has_its_own_test_page_and_pictures_are_shown(): void
    {
        // Opened first, so there is no remembered exam: the menu must still be the TA one.
        $this->get('/mock/mock-ta-rm-01/results')->assertOk()->assertSee('/ta-reasoning"', false);
        $this->get('/exam/ta/mock')->assertOk()->assertSee('/mock/mock-ta-01"', false)->assertSee('/mock/mock-ta-rm-01"', false)
            ->assertDontSee('/mock/mock-01"', false);
        $this->get('/exam/prelim/mock')->assertOk()->assertSee('/mock/mock-01"', false)->assertDontSee('/mock/mock-ta', false);
        $mock = Mock::where('scope', 'section')->get()->first(fn ($m) => collect($m->questions)->contains(fn ($q) => isset($q['figure'])));
        $this->get('/mock/'.$mock->slug)->assertOk()->assertSee('aria-label="પ્રશ્નની આકૃતિ"', false);
    }

    public function test_full_paper_is_scored_with_negative_marking(): void
    {
        $mock = Mock::where('slug', 'mock-ta-01')->firstOrFail();
        $q = $mock->questions;
        $wrong = collect(['A', 'B', 'C', 'D'])->first(fn ($l) => $l !== $q[209]['answer']);

        Livewire::test(MockTest::class, ['slug' => 'mock-ta-01'])
            ->call('choose', 0, $q[0]['answer'])
            ->call('choose', 100, $q[100]['answer'])
            ->call('choose', 209, $wrong)
            ->call('submit')
            ->assertRedirect();

        $attempt = MockAttempt::firstOrFail();
        $this->assertEquals(1.75, (float) $attempt->score);
        $this->assertSame(1, $attempt->section_results['ta-reasoning']['correct']);
        $this->get(route('mock-result', $attempt))->assertOk()
            ->assertSee('/'.$q[209]['topic'], false);
    }

    public function test_timer_starts_with_whole_seconds(): void
    {
        $this->assertMatchesRegularExpression('/left: \d+,/', $this->get('/mock/mock-ta-01')->assertOk()->getContent());
    }

    public function test_exam_screen_has_a_tab_per_section_and_repeats_the_passage(): void
    {
        foreach (Mock::where('exam', 'ta')->where('scope', 'full')->get() as $mock) {
            $passages = Livewire::test(MockTest::class, ['slug' => $mock->slug])->viewData('passages');
            $this->assertCount(8, array_filter($passages), $mock->slug); // 2 passages, 4 more questions on each
        }
        $page = Livewire::test(MockTest::class, ['slug' => 'mock-ta-06']);
        $tabs = $page->viewData('tabs');
        $this->assertSame([30, 30, 10, 10, 10, 120], array_map(fn ($t) => count($t['qs']), $tabs)); // Part B is one tab
        $this->assertSame(range(0, 209), array_merge(...array_column($tabs, 'qs')));
        $this->assertStringContainsString('રમીલાબેન રોજ', $page->viewData('passages')[84]);
        $this->assertSame(6, substr_count($page->html(), 'role="tab"'));
    }

    public function test_exam_and_syllabus_pages_load(): void
    {
        $this->get('/exam/ta')->assertOk();
        $this->get('/exam/ta/syllabus')->assertOk();
    }
}
