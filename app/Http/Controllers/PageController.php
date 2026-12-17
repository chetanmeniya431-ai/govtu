<?php

namespace App\Http\Controllers;

use App\Models\Mock;
use App\Models\MockAttempt;
use App\Models\Topic;
use App\Services\ContentParser;
use App\Support\CurrentUser;
use Illuminate\Support\Facades\Cache;

class PageController extends Controller
{
    public function home()
    {
        $counts = Topic::selectRaw('section, count(*) as n')->groupBy('section')->pluck('n', 'section');

        return view('home', ['sections' => config('tutor.sections'), 'counts' => $counts]);
    }

    public function section(string $section)
    {
        $meta = $this->sectionMeta($section);
        $topics = Topic::where('section', $section)->orderBy('order')->get();

        return view('section', compact('meta', 'topics'));
    }

    public function topic(string $section, string $slug)
    {
        $meta = $this->sectionMeta($section);
        $topic = Topic::where(['section' => $section, 'slug' => $slug])->firstOrFail();
        $siblings = Topic::where('section', $section)->orderBy('order')->get(['id', 'section', 'slug', 'title_gu', 'order']);
        $i = $siblings->search(fn ($t) => $t->id === $topic->id);

        return view('topic', [
            'meta' => $meta,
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

    public function revision(ContentParser $parser, ?string $section = null)
    {
        $sections = collect(config('tutor.sections'))->where('marks', '>', 0)->values();
        $meta = $section ? $sections->firstWhere('slug', $section) : null;
        abort_if($section && ! $meta, 404);
        $html = null;
        if ($meta) {
            $path = config('tutor.content_path')."/revision-{$section}.md";
            $html = Cache::remember("revision:{$section}:".filemtime($path), 3600, fn () => $parser->parseFile($path)['html']);
        }

        return view('revision', compact('sections', 'meta', 'html'));
    }

    public function mocks()
    {
        $attempts = MockAttempt::where('user_id', CurrentUser::get()->id)->whereNotNull('submitted_at')
            ->latest('submitted_at')->get()->groupBy('mock_id');

        return view('mocks', ['mocks' => Mock::orderBy('slug')->get(), 'attempts' => $attempts]);
    }

    public function mockResult(MockAttempt $attempt)
    {
        abort_unless($attempt->user_id === CurrentUser::get()->id && $attempt->submitted_at, 404);
        $topics = Topic::get(['section', 'slug', 'title_gu'])->keyBy(fn ($t) => $t->section.'/'.$t->slug);

        return view('mock-result', [
            'attempt' => $attempt,
            'mock' => $attempt->mock,
            'topics' => $topics,
            'sections' => collect(config('tutor.sections'))->keyBy('slug'),
        ]);
    }

    private function sectionMeta(string $section): array
    {
        $meta = collect(config('tutor.sections'))->firstWhere('slug', $section);
        abort_unless($meta, 404);

        return $meta;
    }
}
