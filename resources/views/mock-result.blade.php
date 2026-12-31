@extends('layouts.app', ['title' => 'પરિણામ'])
@section('content')
    @php($fmt = fn ($n) => rtrim(rtrim(number_format($n, 2), '0'), '.'))
    @php($total = count($mock->questions))
    <a href="{{ route('exam-mocks', $exam['slug']) }}" class="text-sm text-emerald-700 hover:underline">← મોક ટેસ્ટ</a>
    <h1 class="mt-2 text-2xl font-bold">{{ $mock->title }} — પરિણામ</h1>
    <p class="mt-2 text-3xl font-bold text-emerald-700">{{ $fmt($attempt->score) }} <span class="text-lg text-gray-500">/ {{ $total }}</span></p>
    @if ($parts->isNotEmpty())
        <div class="mt-3 grid gap-3 sm:grid-cols-2">
            @foreach ($parts as $p)
                <div class="rounded-lg border p-3 {{ $p['pass'] ? 'border-emerald-300 bg-emerald-50' : 'border-rose-300 bg-rose-50' }}">
                    <div class="font-semibold">{{ $p['title_gu'] }}: {{ $fmt($p['score']) }} / {{ $p['total'] }}</div>
                    <div class="text-sm {{ $p['pass'] ? 'text-emerald-700' : 'text-rose-700' }}">{{ $p['pass'] ? '✔ પાસ' : '✘ નાપાસ' }} — ઓછામાં ઓછા {{ $fmt($p['need']) }} જોઈએ ({{ $exam['pass_percent'] }}%)</div>
                </div>
            @endforeach
        </div>
        <p class="mt-2 text-sm text-gray-600">{{ $parts->every('pass') ? '✔ દરેક ભાગમાં પાસ' : '✘ દરેક ભાગમાં અલગથી '.$exam['pass_percent'].'% લાવવા ફરજિયાત છે' }}</p>
    @else
        <p class="text-sm text-gray-600">{{ $attempt->score >= $exam['pass_percent'] / 100 * $total ? '✔ '.$exam['pass_percent'].'% પાસ ગુણ ઉપર' : '✘ '.$exam['pass_percent'].'% થી ઓછું' }}</p>
    @endif

    <div class="mt-6 overflow-x-auto">
        <table class="w-full rounded-lg bg-white text-sm shadow-sm">
            <thead class="bg-emerald-50 text-left"><tr>
                <th class="px-3 py-2">વિભાગ</th><th class="px-3 py-2">સાચા</th><th class="px-3 py-2">ખોટા</th><th class="px-3 py-2">ખાલી</th><th class="px-3 py-2">ગુણ</th></tr></thead>
            <tbody>
            {{-- MySQL reorders JSON keys, so put the sections back in exam order --}}
            @foreach ($sections->intersectByKeys($attempt->section_results)->map(fn ($s, $slug) => $attempt->section_results[$slug]) as $slug => $r)
                <tr class="border-t border-gray-100">
                    <td class="px-3 py-2">{{ $sections[$slug]['title_gu'] ?? $slug }}</td>
                    <td class="px-3 py-2 text-emerald-700">{{ $r['correct'] }}</td>
                    <td class="px-3 py-2 text-rose-700">{{ $r['wrong'] }}</td>
                    <td class="px-3 py-2">{{ $r['blank'] }}</td>
                    <td class="px-3 py-2 font-semibold">{{ $fmt($r['score']) }} / {{ $r['total'] }}</td>
                </tr>
            @endforeach
            </tbody>
        </table>
    </div>

    <h2 class="mt-8 mb-3 text-lg font-bold text-emerald-800">ખોટા અને ખાલી જવાબ</h2>
    <div class="space-y-3">
        @foreach ($mock->questions as $i => $q)
            @php($given = $attempt->answers[$i] ?? null)
            @continue($given === $q['answer'])
            @php($topic = isset($q['topic']) ? ($topics[$q['topic']] ?? null) : null)
            <div class="rounded-lg border border-gray-200 bg-white p-4 shadow-sm">
                <p class="font-medium whitespace-pre-wrap"><span class="text-gray-400">{{ $i + 1 }}.</span> {{ $q['question'] }}</p>
                @isset($q['figure'])<div class="mt-3 overflow-x-auto text-gray-800">{!! $q['figure'] !!}</div>@endisset
                <p class="mt-2 text-sm">
                    @if ($given)<span class="text-rose-700">તમારો: {{ $given }}. {{ $q['options'][ord($given) - 65] }}</span> · @else<span class="text-gray-500">ખાલી</span> · @endif
                    <span class="text-emerald-700">સાચો: {{ $q['answer'] }}. {{ $q['options'][ord($q['answer']) - 65] }}</span>
                </p>
                @if ($q['reason'])<p class="mt-1 text-sm text-gray-700">{{ $q['reason'] }}</p>@endif
                @if ($topic)
                    <a href="{{ route('topic', explode('/', $q['topic'])) }}" class="mt-2 inline-block text-sm text-emerald-700 hover:underline">📖 વાંચો: {{ $topic->title_gu }} →</a>
                @endif
            </div>
        @endforeach
    </div>
@endsection
