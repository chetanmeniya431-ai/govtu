<?php

namespace App\Http\Controllers;

use App\Models\Mock;
use App\Models\MockAttempt;
use App\Models\Topic;
use App\Services\ContentParser;
use App\Support\CurrentUser;
use App\Support\Exams;
use App\Support\Lang;
use App\Support\Syllabus;
use Illuminate\Support\Facades\Cache;

class PageController extends Controller
{
    public function home()
    {
        $counts = Topic::selectRaw('section, count(*) as n')->groupBy('section')->pluck('n', 'section');
        $exams = Exams::all()->map(function ($exam, $slug) use ($counts) {
            $sections = Exams::sections($slug);

            return $exam + [
                'slug' => $slug,
                'topics' => $sections->sum(fn ($s) => $counts[$s['slug']] ?? 0),
                'mocks' => Mock::where('exam', $slug)->count(),
            ];
        });

        return view('home', ['exams' => $exams]);
    }

    /** Remember the reading language and go back to the page the reader was on. */
    public function language(string $lang)
    {
        return redirect()->back(fallback: route('home'))->withCookie(cookie()->forever(Lang::COOKIE, $lang));
    }

    public function exam(string $exam)
    {
        $meta = $this->examMeta($exam);
        $counts = Topic::selectRaw('section, count(*) as n')->groupBy('section')->pluck('n', 'section');

        return view('exam', [
            'exam' => $meta,
            'sections' => Exams::sections($exam),
            'counts' => $counts,
            'mocks' => Mock::where('exam', $exam)->count(),
        ]);
    }

    public function syllabus(string $exam)
    {
        $meta = $this->examMeta($exam);
        abort_unless($meta['syllabus'], 404);

        return view('syllabus', [
            'exam' => $meta,
            'syllabus' => Syllabus::load($exam),
            'sections' => Exams::sections($exam)->keyBy('slug'),
            'topics' => Topic::whereIn('section', Exams::sections($exam)->pluck('slug'))
                ->get(['section', 'slug', 'title_gu', 'title_en'])->keyBy(fn ($t) => $t->section.'/'.$t->slug),
        ]);
    }

    public function section(string $section)
    {
        $meta = $this->sectionMeta($section);
        $topics = Topic::where('section', $section)->orderBy('order')->get();

        return view('section', compact('meta', 'topics') + ['exam' => Exams::get($meta['exam']), 'lang' => Lang::of($meta)]);
    }

    public function topic(string $section, string $slug)
    {
        $meta = $this->sectionMeta($section);
        $topic = Topic::where(['section' => $section, 'slug' => $slug])->firstOrFail();
        $siblings = Topic::where('section', $section)->orderBy('order')->get(['id', 'section', 'slug', 'title_gu', 'title_en', 'order']);
        $i = $siblings->search(fn ($t) => $t->id === $topic->id);

        return view('topic', [
            'meta' => $meta,
            'lang' => Lang::of($meta),
            'wide' => $meta['exam'] !== 'prelim', // detailed tables wrap instead of scrolling sideways
            'topic' => $topic,
            'prev' => $siblings[$i - 1] ?? null,
            'next' => $siblings[$i + 1] ?? null,
        ]);
    }

    public function cheatSheet(ContentParser $parser)
    {
        $path = config('tutor.content_path').'/cheat-sheet.md';
        $html = Cache::remember('cheat-sheet:'.filemtime($path), 3600, fn () => $parser->parseFile($path)['html']);

        return view('cheat-sheet', ['html' => $html]);
    }

    /** One short page with only the formulas of an exam. */
    public function formulas(ContentParser $parser, string $exam)
    {
        $meta = $this->examMeta($exam);
        abort_unless($meta['formulas'] ?? null, 404);
        $path = config('tutor.content_path').'/'.$meta['formulas'];
        $html = Cache::remember("formulas:{$exam}:".filemtime($path), 3600, fn () => $parser->parseFile($path)['html']);

        return view('formulas', ['html' => $html]);
    }

    public function revision(ContentParser $parser, ?string $section = null)
    {
        $exam = $section ? Exams::ofSection($section) : Exams::current();
        abort_unless($exam, 404);
        $sections = Exams::revisionSections($exam);
        $meta = $section ? $sections->firstWhere('slug', $section) : null;
        abort_if($section && ! $meta, 404);
        $html = null;
        $lang = $meta ? Lang::of($meta) : 'gu';
        if ($meta) {
            $file = "/revision-{$section}.md";
            $path = config('tutor.content_path').$file;
            if ($lang === 'en' && is_file(config('tutor.content_en_path').$file)) {
                $path = config('tutor.content_en_path').$file;
            }
            abort_unless(is_file($path), 404);
            $html = Cache::remember("revision:{$lang}:{$section}:".filemtime($path), 3600, fn () => $parser->parseFile($path)['html']);
        }

        return view('revision', compact('sections', 'meta', 'html', 'lang'));
    }

    /** The tests of one exam only: the exam in the link, or the exam the reader is in. */
    public function mocks(?string $exam = null)
    {
        $exam = $this->examMeta($exam ?? Exams::current());
        $attempts = MockAttempt::where('user_id', CurrentUser::get()->id)->whereNotNull('submitted_at')
            ->latest('submitted_at')->latest('id')->get(['id', 'mock_id', 'score', 'submitted_at'])->groupBy('mock_id');
        $open = MockAttempt::where('user_id', CurrentUser::get()->id)->whereNull('submitted_at')->where(fn ($q) => $q->whereNotNull('paused_at')->orWhereNotNull('timeout_score'))->pluck('mock_id');
        $groups = Mock::where('exam', $exam['slug'])->orderBy('slug')->get()->groupBy('scope');

        return view('mocks', ['exam' => $exam, 'groups' => $groups, 'attempts' => $attempts, 'open' => $open]);
    }

    /** Every result of one test, newest first. */
    public function mockResults(Mock $mock)
    {
        $attempts = MockAttempt::where(['user_id' => CurrentUser::get()->id, 'mock_id' => $mock->id])->whereNotNull('submitted_at')
            ->latest('submitted_at')->latest('id')->get(['id', 'score', 'timeout_score', 'submitted_at']);

        return view('mock-results', ['mock' => $mock, 'attempts' => $attempts]);
    }

    public function mockResult(MockAttempt $attempt)
    {
        abort_unless($attempt->user_id === CurrentUser::get()->id && $attempt->submitted_at, 404);
        $topics = Topic::get(['section', 'slug', 'title_gu'])->keyBy(fn ($t) => $t->section.'/'.$t->slug);
        $sections = collect(config('tutor.sections'))->keyBy('slug');
        $exam = Exams::get($attempt->mock->exam) ?? Exams::get(array_key_first(config('tutor.exams')));

        // Exams with separate parts (Part A / Part B) need the pass mark in every part.
        $partsOf = fn (array $results) => collect($exam['parts'] ?? [])->map(function ($part, $key) use ($results, $sections, $exam) {
            $rows = collect($results)->filter(fn ($r, $s) => ($sections[$s]['part'] ?? null) === $key);
            if ($rows->isEmpty()) {
                return null;
            }
            $total = $rows->sum('total');
            $score = $rows->sum('score');

            return $part + ['total' => $total, 'score' => $score, 'need' => $total * $exam['pass_percent'] / 100, 'pass' => $score >= $total * $exam['pass_percent'] / 100];
        })->filter();

        return view('mock-result', [
            'attempt' => $attempt,
            'mock' => $attempt->mock,
            'passages' => $attempt->mock->passages(),
            'exam' => $exam,
            'parts' => $partsOf($attempt->section_results),
            'timeoutParts' => $attempt->timeout_results ? $partsOf($attempt->timeout_results) : null,
            'topics' => $topics,
            'sections' => $sections,
        ]);
    }

    private function examMeta(string $exam): array
    {
        $meta = Exams::get($exam);
        abort_unless($meta, 404);

        return $meta;
    }

    private function sectionMeta(string $section): array
    {
        $meta = collect(config('tutor.sections'))->firstWhere('slug', $section);
        abort_unless($meta, 404);

        return $meta;
    }
}
