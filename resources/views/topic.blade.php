@extends('layouts.app', ['title' => $topic->title_gu])
@section('content')
    <a href="{{ route('section', $topic->section) }}" class="text-sm text-emerald-700 hover:underline">← {{ $meta['title_gu'] }}</a>
    <div class="mt-2 flex flex-wrap items-start justify-between gap-3">
        <h1 class="text-2xl font-bold">{{ $topic->title_gu }}
            <span class="block text-base font-normal text-gray-500">{{ $topic->title_en }}</span></h1>
        <livewire:revision-toggle :topic-id="$topic->id" />
    </div>

    <article class="content mt-6 rounded-lg border border-gray-200 bg-white p-4 shadow-sm sm:p-6">
        {!! $topic->body_html !!}
    </article>

    <nav class="mt-8 flex justify-between gap-3 text-sm">
        @if ($prev)<a href="{{ $prev->url() }}" class="text-emerald-700 hover:underline">← {{ $prev->title_gu }}</a>@else<span></span>@endif
        @if ($next)<a href="{{ $next->url() }}" class="text-right text-emerald-700 hover:underline">{{ $next->title_gu }} →</a>@endif
    </nav>
@endsection
