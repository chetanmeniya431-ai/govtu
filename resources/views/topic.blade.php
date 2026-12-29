@extends('layouts.app', ['title' => $lang === 'en' ? $topic->title_en : $topic->title_gu])
@section('content')
    <a href="{{ route('section', $topic->section) }}" class="text-sm text-emerald-700 hover:underline">← {{ \App\Support\Lang::title($meta, $lang) }}</a>
    <div class="mt-2 flex flex-wrap items-start justify-between gap-3">
        <h1 class="text-2xl font-bold">{{ \App\Support\Lang::title($topic, $lang) }}
            <span class="block text-base font-normal text-gray-500">{{ $lang === 'en' ? $topic->title_gu : $topic->title_en }}</span></h1>
        @if (\App\Support\Lang::bilingual($meta))<x-lang-toggle />@endif
    </div>

    @if ($lang === 'en' && ! $topic->body_html_en)
        <p class="mt-4 rounded-lg border border-amber-200 bg-amber-50 p-3 text-sm text-amber-900">This page is not available in English yet. Showing Gujarati.</p>
    @endif

    <article lang="{{ $lang === 'en' && $topic->body_html_en ? 'en' : 'gu' }}" class="content {{ ($wide ?? false) ? 'content-wrap ' : '' }}mt-6 rounded-lg border border-gray-200 bg-white p-4 shadow-sm sm:p-6">
        {!! $lang === 'en' && $topic->body_html_en ? $topic->body_html_en : $topic->body_html !!}
    </article>

    <nav class="mt-8 flex justify-between gap-3 text-sm">
        @if ($prev)<a href="{{ $prev->url() }}" class="text-emerald-700 hover:underline">← {{ \App\Support\Lang::title($prev, $lang) }}</a>@else<span></span>@endif
        @if ($next)<a href="{{ $next->url() }}" class="text-right text-emerald-700 hover:underline">{{ \App\Support\Lang::title($next, $lang) }} →</a>@endif
    </nav>
@endsection
