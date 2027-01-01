<?php

namespace Tests\Feature;

use App\Livewire\MockTest;
use App\Models\Mock;
use App\Models\MockAttempt;
use App\Models\Topic;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Livewire\Livewire;
use Tests\TestCase;

class TutorTest extends TestCase
{
    use RefreshDatabase;

    protected $seed = true;

    public function test_every_section_has_topics_in_the_required_shape(): void
    {
        foreach (config('tutor.sections') as $s) {
            $this->assertGreaterThan(0, Topic::where('section', $s['slug'])->count(), $s['slug'].' has no topics');
        }
        foreach (Topic::all() as $t) {
            $this->assertCount(0, $t->mcqs, $t->slug.' should have no practice MCQs');
            foreach (['નિયમ', 'ટ્રિક', 'ઉદાહરણ'] as $h) {
                $this->assertStringContainsString($h, $t->body_html, "{$t->slug} missing {$h}");
            }
        }
    }

    public function test_all_pages_load(): void
    {
        foreach (['/', '/cheat-sheet', '/mock', '/revision'] as $u) {
            $this->get($u)->assertOk();
        }
        foreach (config('tutor.sections') as $s) {
            $this->get('/'.$s['slug'])->assertOk()->assertDontSee('હજુ તૈયાર');
        }
        foreach (Topic::all() as $t) {
            $this->get($t->url())->assertOk()->assertSee($t->title_gu)->assertDontSee('Practice MCQs');
        }
        $this->get('/maths/does-not-exist')->assertNotFound();
    }

    public function test_revision_pages_cover_every_topic(): void
    {
        $this->get('/revision')->assertOk();
        foreach (['maths', 'reasoning', 'english', 'gujarati', 'gk'] as $section) {
            $res = $this->get('/revision/'.$section)->assertOk();
            foreach (Topic::where('section', $section)->where('order', '>', 0)->get() as $t) {
                $res->assertSee('href="/'.$t->section.'/'.$t->slug.'"', false);
            }
        }
        $this->get('/revision/strategy')->assertNotFound();
    }

    public function test_mock_scoring_uses_negative_marking_and_links_wrong_answers(): void
    {
        $mock = Mock::where('slug', 'mock-16')->firstOrFail();
        $q = $mock->questions;
        $wrong = fn ($i) => collect(['A', 'B', 'C', 'D'])->first(fn ($l) => $l !== $q[$i]['answer']);

        Livewire::test(MockTest::class, ['slug' => 'mock-16'])
            ->call('choose', 0, $q[0]['answer'])
            ->call('choose', 1, $q[1]['answer'])
            ->call('choose', 2, $wrong(2))
            ->call('choose', 3, $q[3]['answer'])
            ->call('choose', 3, null) // cleared → blank
            ->call('choose', 999, 'A') // no such question: ignored
            ->call('submit')
            ->assertRedirect();

        $attempt = MockAttempt::firstOrFail();
        $this->assertEquals(1.75, (float) $attempt->score); // 2 right − 0.25
        $this->assertSame(2, $attempt->section_results['reasoning']['correct']);
        $this->assertSame(1, $attempt->section_results['reasoning']['wrong']);
        $this->assertSame(30, $attempt->section_results['maths']['blank']);

        $topic = Topic::where(['section' => 'reasoning', 'slug' => explode('/', $q[2]['topic'])[1]])->first();
        $page = $this->get(route('mock-result', $attempt))->assertOk()->assertSee($topic->url(), false)
            ->assertSee('✘ તમારો જવાબ')->assertSee('✔ સાચો જવાબ')->assertSee('✔ તમારો જવાબ સાચો');
        // Every question is listed, in paper order.
        preg_match_all('/data-state="(\w+)"/', $page->getContent(), $m);
        $this->assertSame(['right', 'right', 'wrong', 'blank'], array_slice($m[1], 0, 4));
        $this->assertCount(count($q), $m[1]);
    }

    public function test_pause_stops_the_clock_and_resume_continues_it(): void
    {
        $this->freezeSecond();
        $test = fn () => Livewire::test(MockTest::class, ['slug' => 'mock-16']);
        $total = Mock::where('slug', 'mock-16')->value('minutes') * 60;
        $list = route('exam-mocks', Mock::where('slug', 'mock-16')->value('exam'));

        $page = $test();
        $this->travel(10)->minutes();
        $page->call('pause')->assertReturned($total - 600);
        $this->travel(5)->hours();
        $page->call('pause')->assertReturned($total - 600); // a second tap changes nothing
        $test()->assertViewHas('paused', true)->assertViewHas('secondsLeft', $total - 600); // page opened again
        $this->get($list)->assertSee('ફરી ચાલુ કરો');
        $page->call('timeUp', [])->assertReturned($total - 600); // the clock of another tab cannot end a paused test
        $this->assertNull(MockAttempt::firstOrFail()->submitted_at);

        $page->call('resume')->assertReturned($total - 600);
        $this->travel(1)->minutes();
        $page->call('resume')->assertReturned($total - 660);
        $this->get($list)->assertDontSee('ફરી ચાલુ કરો');
        $this->travel(3)->hours();
        $page->call('pause')->assertReturned(0); // time is over: cannot be paused
        $page->call('submit', [])->assertRedirect();
        $this->assertSame(1, MockAttempt::count());
    }

    public function test_after_time_out_the_reader_can_go_on_and_sees_both_results(): void
    {
        $mock = Mock::where('slug', 'mock-16')->firstOrFail();
        $q = $mock->questions;
        $page = Livewire::test(MockTest::class, ['slug' => 'mock-16'])->call('choose', 0, $q[0]['answer']);
        $this->travel($mock->minutes)->minutes();
        $page->call('timeUp', [0 => $q[0]['answer'], 1 => $q[1]['answer']])->assertReturned(0)->assertNoRedirect();
        $page->call('choose', 2, $q[2]['answer']);
        $page->call('timeUp', [])->assertReturned(0); // kept only once
        Livewire::test(MockTest::class, ['slug' => 'mock-16'])->assertViewHas('over', true); // opened again: still open
        $this->get(route('exam-mocks', $mock->exam))->assertSee('ફરી ચાલુ કરો');
        $page->call('submit')->assertRedirect();

        $attempt = MockAttempt::firstOrFail();
        $this->assertEquals([2, 3], [(float) $attempt->timeout_score, (float) $attempt->score]);
        $this->get(route('mock-result', $attempt))->assertOk()->assertSee('સમય પૂરો થયો ત્યારે')->assertSee('છેલ્લું પરિણામ');
        $this->get(route('mock-results', $mock))->assertOk()->assertSee('સમયમાં 2 ·');
        $page->call('timeUp', [])->assertReturned(-1);
    }

    public function test_test_list_shows_only_the_last_result_and_links_to_all(): void
    {
        $mock = Mock::where('slug', 'mock-16')->firstOrFail();
        $user = \App\Support\CurrentUser::get()->id;
        $make = fn ($score, $at) => MockAttempt::create(['user_id' => $user, 'mock_id' => $mock->id, 'score' => $score,
            'answers' => [], 'section_results' => [], 'started_at' => $at, 'submitted_at' => $at]);
        $old = $make(11, now()->subDay());
        $last = $make(22, now());

        $this->get(route('exam-mocks', $mock->exam))->assertOk()
            ->assertSee(route('mock-result', $last).'"', false)->assertDontSee(route('mock-result', $old).'"', false)
            ->assertSee(route('mock-results', $mock).'"', false);
        $this->get(route('mock-results', $mock))->assertOk()
            ->assertSeeInOrder([route('mock-result', $last).'"', route('mock-result', $old).'"'], false);
    }
}
