<?php

namespace Tests\Feature;

use App\Livewire\MockTest;
use App\Livewire\RevisionToggle;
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

    public function test_revision_toggle_lists_topic(): void
    {
        $topic = Topic::where('slug', 'syllogism')->firstOrFail();
        Livewire::test(RevisionToggle::class, ['topicId' => $topic->id])->call('toggle')->assertSet('marked', true);
        $this->get('/revision')->assertSee($topic->title_gu);
        Livewire::test(RevisionToggle::class, ['topicId' => $topic->id])->call('toggle')->assertSet('marked', false);
        $this->assertSame(0, \App\Models\Revision::count());
        $this->get('/revision')->assertSee('હજુ કોઈ વિષય માર્ક નથી');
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
            ->call('choose', 3, $q[3]['answer']) // tap again clears → blank
            ->call('submit')
            ->assertRedirect();

        $attempt = MockAttempt::firstOrFail();
        $this->assertEquals(1.75, (float) $attempt->score); // 2 right − 0.25
        $this->assertSame(2, $attempt->section_results['reasoning']['correct']);
        $this->assertSame(1, $attempt->section_results['reasoning']['wrong']);
        $this->assertSame(30, $attempt->section_results['maths']['blank']);

        $topic = Topic::where(['section' => 'reasoning', 'slug' => explode('/', $q[2]['topic'])[1]])->first();
        $this->get(route('mock-result', $attempt))->assertOk()->assertSee($topic->url(), false);
    }
}
