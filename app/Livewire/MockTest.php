<?php

namespace App\Livewire;

use App\Models\Mock;
use App\Models\MockAttempt;
use App\Support\CurrentUser;
use Livewire\Attributes\Layout;
use Livewire\Attributes\Locked;
use Livewire\Attributes\Renderless;
use Livewire\Component;

#[Layout('layouts.app')]
class MockTest extends Component
{
    #[Locked]
    public int $attemptId;

    public array $answers = [];

    public function mount(string $slug): void
    {
        $mock = Mock::where('slug', $slug)->firstOrFail();
        $attempt = MockAttempt::firstOrCreate(
            ['user_id' => CurrentUser::get()->id, 'mock_id' => $mock->id, 'submitted_at' => null],
            ['answers' => [], 'started_at' => now()],
        );
        $this->attemptId = $attempt->id;
        $this->answers = $attempt->answers;
    }

    /** Saves one answer. Renderless: the page shows the choice itself (a 210-question re-render per tap is slow). */
    #[Renderless]
    public function choose(int $index, string $letter): void
    {
        $attempt = $this->attempt();
        if ($attempt->submitted_at || ! isset($attempt->mock->questions[$index])) {
            return;
        }
        if (($this->answers[$index] ?? null) === $letter) {
            unset($this->answers[$index]); // tap again to clear: blank costs nothing
        } elseif (in_array($letter, ['A', 'B', 'C', 'D'], true)) {
            $this->answers[$index] = $letter;
        }
        $attempt->update(['answers' => $this->answers]);
    }

    public function submit()
    {
        $attempt = $this->attempt();
        if (! $attempt->submitted_at) {
            $neg = (float) config('tutor.negative_mark');
            $results = [];
            foreach ($attempt->mock->questions as $i => $q) {
                $r = &$results[$q['section']];
                $r ??= ['total' => 0, 'correct' => 0, 'wrong' => 0, 'blank' => 0, 'score' => 0.0];
                $r['total']++;
                $given = $this->answers[$i] ?? null;
                if ($given === null) {
                    $r['blank']++;
                } elseif ($given === $q['answer']) {
                    $r['correct']++;
                    $r['score'] += 1;
                } else {
                    $r['wrong']++;
                    $r['score'] -= $neg;
                }
                unset($r);
            }
            $attempt->update([
                'answers' => $this->answers,
                'section_results' => $results,
                'score' => array_sum(array_column($results, 'score')),
                'submitted_at' => now(),
            ]);
        }

        return $this->redirectRoute('mock-result', $attempt->id);
    }

    private function attempt(): MockAttempt
    {
        return MockAttempt::with('mock')
            ->where('user_id', CurrentUser::get()->id)->findOrFail($this->attemptId);
    }

    public function render()
    {
        $attempt = $this->attempt();
        $deadline = $attempt->started_at->copy()->addMinutes($attempt->mock->minutes);

        return view('livewire.mock-test', [
            'mock' => $attempt->mock,
            'secondsLeft' => max(0, (int) ceil(now()->diffInSeconds($deadline, false))),
            'sections' => collect(config('tutor.sections'))->keyBy('slug'),
        ])->title($attempt->mock->title);
    }
}
