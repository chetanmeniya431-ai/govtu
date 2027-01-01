<?php

namespace App\Livewire;

use App\Models\Mock;
use App\Models\MockAttempt;
use App\Support\CurrentUser;
use Illuminate\Support\Facades\DB;
use Livewire\Attributes\Layout;
use Livewire\Attributes\Locked;
use Livewire\Attributes\Renderless;
use Livewire\Component;

#[Layout('layouts.app', ['focus' => true])]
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

    /**
     * Saves one answer (null = blank). Sets the value instead of toggling it, on the row in the database,
     * so quick taps or a repeated request cannot bring back or lose an answer.
     * Returns true so the browser knows the answer has arrived.
     * Renderless: the page shows the choice itself (a 210-question re-render per tap is slow).
     */
    #[Renderless]
    public function choose(int $index, ?string $letter): bool
    {
        return DB::transaction(function () use ($index, $letter) {
            $attempt = $this->attempt(lock: true);
            if ($attempt->submitted_at) {
                return true;
            }
            $answers = $attempt->answers;
            unset($answers[$index]);
            $attempt->update(['answers' => $answers + $this->valid($attempt->mock, [$index => $letter])]);

            return true;
        });
    }

    /** Stops the clock, also when the page is closed. Returns the seconds left (0 = time is over, not paused). */
    #[Renderless]
    public function pause(): int
    {
        return DB::transaction(function () {
            $attempt = $this->attempt(lock: true);
            if (! $attempt->submitted_at && ! $attempt->paused_at && $attempt->secondsLeft() > 0) {
                $attempt->update(['paused_at' => now()]);
            }

            return $attempt->secondsLeft();
        });
    }

    /** Starts the clock again: the start moves forward by the length of the pause. Returns the seconds left. */
    #[Renderless]
    public function resume(): int
    {
        return DB::transaction(function () {
            $attempt = $this->attempt(lock: true);
            if (! $attempt->submitted_at && $attempt->paused_at) {
                $attempt->update([
                    'started_at' => $attempt->started_at->copy()->addSeconds((int) $attempt->paused_at->diffInSeconds(now())),
                    'paused_at' => null,
                ]);
            }

            return $attempt->secondsLeft();
        });
    }

    /**
     * The clock reached 0: keeps the result of this moment once; the test stays open so the reader can go on.
     * Returns 0 when kept, the seconds left when the test still has time here (e.g. paused in another tab),
     * or -1 when it is already submitted.
     */
    #[Renderless]
    public function timeUp(array $answers): int
    {
        return DB::transaction(function () use ($answers) {
            $attempt = $this->attempt(lock: true);
            if ($attempt->submitted_at) {
                return -1;
            }
            if ($attempt->timeout_results) {
                return 0;
            }
            if ($attempt->paused_at || $attempt->secondsLeft() > 5) {
                return max(1, $attempt->secondsLeft());
            }
            $sheet = $this->valid($attempt->mock, $answers);
            $results = $this->results($attempt->mock, $sheet);
            $attempt->update([
                'answers' => $sheet,
                'timeout_results' => $results,
                'timeout_score' => array_sum(array_column($results, 'score')),
            ]);

            return 0;
        });
    }

    /** @param array|null $answers the full answer sheet from the browser, in case an earlier save did not arrive */
    public function submit(?array $answers = null)
    {
        $attempt = $this->attempt();
        if (! $attempt->submitted_at) {
            $sheet = $answers === null ? $attempt->answers : $this->valid($attempt->mock, $answers);
            $results = $this->results($attempt->mock, $sheet);
            $attempt->update([
                'answers' => $sheet,
                'section_results' => $results,
                'score' => array_sum(array_column($results, 'score')),
                'submitted_at' => now(),
                'paused_at' => null,
            ]);
        }

        return $this->redirectRoute('mock-result', $attempt->id);
    }

    /** Right, wrong, blank and marks per section for one answer sheet. */
    private function results(Mock $mock, array $sheet): array
    {
        $neg = (float) config('tutor.negative_mark');
        $results = [];
        foreach ($mock->questions as $i => $q) {
            $r = &$results[$q['section']];
            $r ??= ['total' => 0, 'correct' => 0, 'wrong' => 0, 'blank' => 0, 'score' => 0.0];
            $r['total']++;
            $given = $sheet[$i] ?? null;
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

        return $results;
    }

    /** Keeps only A–D answers to questions that exist. */
    private function valid(Mock $mock, array $answers): array
    {
        return array_filter($answers, fn ($letter, $i) => isset($mock->questions[$i]) && in_array($letter, ['A', 'B', 'C', 'D'], true), ARRAY_FILTER_USE_BOTH);
    }

    private function attempt(bool $lock = false): MockAttempt
    {
        return MockAttempt::with('mock')->when($lock, fn ($q) => $q->lockForUpdate())
            ->where('user_id', CurrentUser::get()->id)->findOrFail($this->attemptId);
    }

    /** Tabs in paper order, each with the numbers (index) of its questions: one per section, or one for a whole part (`tab` in config). */
    private function tabs(Mock $mock): array
    {
        $sections = collect(config('tutor.sections'))->keyBy('slug');
        $parts = config("tutor.exams.{$mock->exam}.parts") ?? [];

        return collect($mock->questions)->map(fn ($q, $i) => [
            'i' => $i,
            'tab' => isset($parts[$sections[$q['section']]['part'] ?? '']['tab']) ? $sections[$q['section']]['part'] : $q['section'],
        ])->groupBy('tab')
            ->map(fn ($rows, $slug) => [
                'slug' => $slug,
                'title' => $parts[$slug]['tab'] ?? $sections[$slug]['title_gu'] ?? $slug,
                'part' => $parts[$sections[$slug]['part'] ?? $slug]['title_gu'] ?? null,
                'qs' => $rows->pluck('i')->all(),
            ])->values()->all();
    }

    /** One question is shown at a time, so "(ઉપરનો ફકરો)" / "(Passage above)" questions get their passage again. */
    private function passages(array $questions): array
    {
        $out = [];
        $passage = null;
        foreach ($questions as $i => $q) {
            if (preg_match('/^\((ઉપરનો ફકરો|Passage above)\)/u', $q['question'])) {
                $out[$i] = $passage;
            } elseif (($end = strrpos($q['question'], "\n\n")) !== false) {
                $passage = substr($q['question'], 0, $end);
            }
        }

        return $out;
    }

    public function render()
    {
        $attempt = $this->attempt();

        return view('livewire.mock-test', [
            'mock' => $attempt->mock,
            'secondsLeft' => $attempt->secondsLeft(),
            'paused' => (bool) $attempt->paused_at,
            'over' => (bool) $attempt->timeout_results,
            'tabs' => $this->tabs($attempt->mock),
            'passages' => $this->passages($attempt->mock->questions),
        ])->title($attempt->mock->title);
    }
}
