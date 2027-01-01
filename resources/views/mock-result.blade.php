@extends('layouts.app', ['title' => 'પરિણામ'])
@section('content')
    @php($fmt = fn ($n) => rtrim(rtrim(number_format($n, 2), '0'), '.'))
    @php($total = count($mock->questions))
    <a href="{{ route('exam-mocks', $exam['slug']) }}" class="text-sm text-emerald-700 hover:underline">← મોક ટેસ્ટ</a>
    <h1 class="mt-2 text-2xl font-bold">{{ $mock->title }} — પરિણામ</h1>
    @if ($attempt->timeout_results)
        {{-- The time ran out and the reader could go on: both results --}}
        <div class="mt-4 grid gap-4 md:grid-cols-2">
            <section class="rounded-lg border border-amber-300 bg-white p-4 shadow-sm">
                <h2 class="font-bold text-amber-700">⏰ સમય પૂરો થયો ત્યારે</h2>
                @include('partials.mock-score', ['score' => $attempt->timeout_score, 'parts' => $timeoutParts])
            </section>
            <section class="rounded-lg border border-emerald-300 bg-white p-4 shadow-sm">
                <h2 class="font-bold text-emerald-800">🏁 છેલ્લું પરિણામ (વધારાના સમય સાથે)</h2>
                @include('partials.mock-score', ['score' => $attempt->score])
            </section>
        </div>
    @else
        @include('partials.mock-score', ['score' => $attempt->score])
    @endif

    <div class="mt-6 overflow-x-auto">
        <table class="w-full rounded-lg bg-white text-sm shadow-sm">
            <thead class="bg-emerald-50 text-left"><tr>
                <th class="px-3 py-2">વિભાગ</th><th class="px-3 py-2">સાચા</th><th class="px-3 py-2">ખોટા</th><th class="px-3 py-2">ખાલી</th>@if ($attempt->timeout_results)<th class="px-3 py-2">સમયમાં ગુણ</th>@endif<th class="px-3 py-2">{{ $attempt->timeout_results ? 'છેલ્લા ગુણ' : 'ગુણ' }}</th></tr></thead>
            <tbody>
            {{-- MySQL reorders JSON keys, so put the sections back in exam order --}}
            @foreach ($sections->intersectByKeys($attempt->section_results)->map(fn ($s, $slug) => $attempt->section_results[$slug]) as $slug => $r)
                <tr class="border-t border-gray-100">
                    <td class="px-3 py-2">{{ $sections[$slug]['title_gu'] ?? $slug }}</td>
                    <td class="px-3 py-2 text-emerald-700">{{ $r['correct'] }}</td>
                    <td class="px-3 py-2 text-rose-700">{{ $r['wrong'] }}</td>
                    <td class="px-3 py-2">{{ $r['blank'] }}</td>
                    @if ($attempt->timeout_results)<td class="px-3 py-2 text-amber-700">{{ $fmt($attempt->timeout_results[$slug]['score']) }}</td>@endif
                    <td class="px-3 py-2 font-semibold">{{ $fmt($r['score']) }} / {{ $r['total'] }}</td>
                </tr>
            @endforeach
            </tbody>
        </table>
    </div>

    {{-- Every question in paper order: the reader's answer and the right one --}}
    @php($states = collect($mock->questions)->map(fn ($q, $i) => match ($attempt->answers[$i] ?? null) { null => 'blank', $q['answer'] => 'right', default => 'wrong' }))
    @php($labels = ['right' => '✔ સાચો', 'wrong' => '✘ ખોટો', 'blank' => '– ખાલી'])
    <div x-data="{ show: 'all' }">
        <h2 class="mt-8 text-lg font-bold text-emerald-800">બધા સવાલ અને જવાબ</h2>
        <div class="sticky top-[53px] z-10 lg:top-0 -mx-1 flex flex-wrap gap-2 bg-gray-50 px-1 py-3">
            @foreach (['all' => 'બધા', 'wrong' => 'ખોટા', 'right' => 'સાચા', 'blank' => 'ખાલી'] as $key => $label)
                <button type="button" @click="show = '{{ $key }}'" :aria-pressed="show === '{{ $key }}'"
                    :class="show === '{{ $key }}' ? 'bg-emerald-600 text-white' : 'bg-white text-emerald-700'"
                    class="rounded-full border border-emerald-600 px-3 py-1 text-sm font-medium">{{ $label }} ({{ $key === 'all' ? $total : $states->filter(fn ($s) => $s === $key)->count() }})</button>
            @endforeach
        </div>
        <div class="space-y-3">
            @foreach ($mock->questions as $i => $q)
                @php($given = $attempt->answers[$i] ?? null)
                @php($state = $states[$i])
                @php($topic = isset($q['topic']) ? ($topics[$q['topic']] ?? null) : null)
                <div x-show="show === 'all' || show === '{{ $state }}'" data-state="{{ $state }}"
                    class="rounded-lg border border-l-4 bg-white p-4 shadow-sm {{ ['right' => 'border-emerald-300', 'wrong' => 'border-rose-300', 'blank' => 'border-gray-300'][$state] }}">
                    <div class="mb-2 flex items-center justify-between gap-3 text-sm">
                        <span class="text-gray-500">{{ $i + 1 }} · {{ $sections[$q['section']]['title_gu'] ?? $q['section'] }}</span>
                        <span class="shrink-0 font-semibold {{ ['right' => 'text-emerald-700', 'wrong' => 'text-rose-700', 'blank' => 'text-gray-500'][$state] }}">{{ $labels[$state] }}</span>
                    </div>
                    @isset($passages[$i])<div class="mb-3 max-h-60 overflow-y-auto rounded-md border border-gray-200 bg-gray-50 p-3 text-sm whitespace-pre-wrap">{{ $passages[$i] }}</div>@endisset
                    <p class="font-medium whitespace-pre-wrap">{{ $q['question'] }}</p>
                    @isset($q['figure'])<div class="mt-3 overflow-x-auto text-gray-800">{!! $q['figure'] !!}</div>@endisset
                    <ul class="mt-3 space-y-1 text-sm">
                        @foreach ($q['options'] as $k => $opt)
                            @php($letter = chr(65 + $k))
                            <li class="flex justify-between gap-3 rounded-md border px-3 py-2 {{ $letter === $q['answer'] ? 'border-emerald-300 bg-emerald-50 text-emerald-800' : ($letter === $given ? 'border-rose-300 bg-rose-50 text-rose-700' : 'border-gray-200') }}">
                                <span class="whitespace-pre-wrap">{{ $letter }}. {{ $opt }}</span>
                                @if ($letter === $q['answer'])<span class="shrink-0 font-semibold">✔ {{ $letter === $given ? 'તમારો જવાબ સાચો' : 'સાચો જવાબ' }}</span>@elseif ($letter === $given)<span class="shrink-0 font-semibold">✘ તમારો જવાબ</span>@endif
                            </li>
                        @endforeach
                    </ul>
                    @if ($q['reason'])<p class="mt-2 text-sm whitespace-pre-wrap text-gray-700">{{ $q['reason'] }}</p>@endif
                    @if ($topic && $state !== 'right')
                        <a href="{{ route('topic', explode('/', $q['topic'])) }}" class="mt-2 inline-block text-sm text-emerald-700 hover:underline">📖 વાંચો: {{ $topic->title_gu }} →</a>
                    @endif
                </div>
            @endforeach
        </div>
    </div>
@endsection
