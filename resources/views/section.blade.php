@extends('layouts.app', ['title' => \App\Support\Lang::title($meta, $lang)])
@section('content')
    @php($en = $lang === 'en')
    <a href="{{ route('exam', $exam['slug']) }}" class="text-sm text-emerald-700 hover:underline">← {{ \App\Support\Lang::title($exam, $lang) }}</a>
    <div class="mt-2 flex flex-wrap items-start justify-between gap-3">
        <h1 class="text-2xl font-bold">{{ \App\Support\Lang::title($meta, $lang) }} <span class="text-lg font-normal text-gray-400">({{ $en ? $meta['title_gu'] : $meta['title_en'] }})</span></h1>
        @if (\App\Support\Lang::bilingual($meta))<x-lang-toggle />@endif
    </div>
    @if ($meta['marks'])<p class="mt-1 text-gray-600">પરીક્ષામાં {{ $meta['marks'] }} ગુણ</p>
    @elseif (! empty($meta['part']))<p class="mt-1 text-gray-600">@if ($en)Counts towards the {{ $exam['parts'][$meta['part']]['marks'] }} marks of {{ $exam['parts'][$meta['part']]['title_en'] }} (the notice gives no marks per subject)@else{{ $exam['parts'][$meta['part']]['title_gu'] }} ના {{ $exam['parts'][$meta['part']]['marks'] }} ગુણમાં સમાવેશ (નોટિસમાં વિષયવાર ગુણ આપ્યા નથી)@endif</p>@endif

    @if ($topics->isEmpty())
        <p class="mt-6 rounded-lg border border-dashed border-gray-300 bg-white p-6 text-gray-500">આ વિભાગના વિષય હજુ તૈયાર થઈ રહ્યા છે.</p>
    @else
        <ol class="mt-6 space-y-2">
            @foreach ($topics as $t)
                <li>
                    <a href="{{ $t->url() }}" class="flex items-center justify-between gap-3 rounded-lg border border-gray-200 bg-white px-4 py-3 shadow-sm hover:border-emerald-300">
                        <span><span class="text-gray-400">{{ $loop->iteration }}.</span> {{ \App\Support\Lang::title($t, $lang) }}
                            <span class="block text-sm text-gray-500">{{ $en ? $t->title_gu : $t->title_en }}</span></span>
                    </a>
                </li>
            @endforeach
        </ol>
    @endif
@endsection
