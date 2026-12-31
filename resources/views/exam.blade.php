@extends('layouts.app', ['title' => $exam['title_gu']])
@section('content')
    <a href="{{ route('home') }}" class="text-sm text-emerald-700 hover:underline">← બધી પરીક્ષા</a>
    <h1 class="mt-2 text-2xl font-bold">{{ $exam['title_gu'] }}</h1>
    <p class="text-gray-500">{{ $exam['title_en'] }} · જાહેરાત {{ $exam['notice'] }}</p>
    <p class="mt-2 text-gray-700">{{ $exam['questions'] }} પ્રશ્ન · {{ $exam['minutes'] }} મિનિટ · ખોટા જવાબ પર −0.25 · કેલ્ક્યુલેટર નહીં.
        @if ($exam['parts'])
            {{ collect($exam['parts'])->map(fn ($p) => $p['title_gu'].' '.$p['marks'].' ગુણ')->join(', ') }}.
            <strong class="text-emerald-800">દરેક ભાગમાં અલગ {{ $exam['pass_percent'] }}% ફરજિયાત.</strong>
        @else
            ઓછામાં ઓછા {{ $exam['pass_percent'] }}% ગુણ જરૂરી.
        @endif
    </p>

    @php($lastPart = null)
    <div class="mt-6 grid gap-3 sm:grid-cols-2">
        @foreach ($sections as $s)
            @php($lang = \App\Support\Lang::of($s))
            @if (($s['part'] ?? null) !== $lastPart)
                @php($lastPart = $s['part'] ?? null)
                @if ($lastPart)
                    <div class="mt-2 flex flex-wrap items-center justify-between gap-2 sm:col-span-2">
                        <h2 class="text-lg font-bold text-emerald-800">{{ \App\Support\Lang::title($exam['parts'][$lastPart], $lang) }} <span class="text-sm font-normal text-gray-500">({{ $exam['parts'][$lastPart]['marks'] }} {{ $lang === 'en' ? 'marks' : 'ગુણ' }})</span></h2>
                        @if (\App\Support\Lang::bilingual($s))<x-lang-toggle />@endif
                    </div>
                @endif
            @endif
            <a href="{{ route('section', $s['slug']) }}" class="rounded-lg border border-gray-200 bg-white p-4 shadow-sm hover:border-emerald-300">
                <div class="flex items-baseline justify-between gap-2">
                    <span class="font-semibold">{{ \App\Support\Lang::title($s, $lang) }}</span>
                    <span class="shrink-0 text-sm text-emerald-700">{{ $s['marks'] ? $s['marks'].' ગુણ' : ($s['marks'] === 0 ? 'સહાયક' : '') }}</span>
                </div>
                <div class="text-sm text-gray-500">{{ $lang === 'en' ? $s['title_gu'] : $s['title_en'] }} · {{ $counts[$s['slug']] ?? 0 }} {{ $lang === 'en' ? 'topics' : 'વિષય' }}</div>
            </a>
        @endforeach
    </div>

    <div class="mt-6 flex flex-wrap gap-3">
        @if ($exam['syllabus'])
            <a href="{{ route('syllabus', $exam['slug']) }}" class="rounded-md bg-emerald-600 px-4 py-2 font-medium text-white hover:bg-emerald-700">અભ્યાસક્રમ ચેકલિસ્ટ</a>
        @endif
        <a href="{{ route('exam-mocks', $exam['slug']) }}" class="rounded-md border border-emerald-600 px-4 py-2 font-medium text-emerald-700 hover:bg-emerald-50">મોક ટેસ્ટ{{ $mocks ? " ($mocks)" : '' }}</a>
        <a href="{{ route('cheat-sheet') }}" class="rounded-md border border-emerald-600 px-4 py-2 font-medium text-emerald-700 hover:bg-emerald-50">ચીટ શીટ</a>
    </div>
@endsection
