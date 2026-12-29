@extends('layouts.app', ['title' => $meta ? \App\Support\Lang::title($meta, $lang).($lang === 'en' ? ' — Revision' : ' — રિવિઝન') : 'છેલ્લી રિવિઝન'])
@section('content')
    <div class="cheat">
        <div class="no-print flex flex-wrap items-center justify-between gap-3">
            <h1 class="text-2xl font-bold">છેલ્લી રિવિઝન <span class="text-lg font-normal text-gray-400">(Revision)</span></h1>
            @if ($meta)
                <button type="button" onclick="window.print()" class="rounded-md bg-emerald-600 px-4 py-2 text-sm font-medium text-white hover:bg-emerald-700">🖨 પ્રિન્ટ (A4)</button>
            @endif
        </div>
        <p class="no-print mt-2 text-sm text-gray-600">પરીક્ષા પહેલાં ઝડપથી વાંચવા: દરેક પ્રકરણના મુખ્ય સૂત્ર, નિયમ અને ટ્રિક એક જ પાના પર.</p>

        <nav class="no-print mt-4 flex flex-wrap gap-2">
            @foreach ($sections as $s)
                <a href="{{ route('revision', $s['slug']) }}"
                   class="rounded-md border px-3 py-1.5 text-sm font-medium {{ ($meta['slug'] ?? null) === $s['slug'] ? 'border-emerald-600 bg-emerald-600 text-white' : 'border-gray-300 bg-white text-gray-700 hover:border-emerald-300' }}">
                    {{ \App\Support\Lang::title($s, \App\Support\Lang::of($s)) }}@if ($s['marks']) <span class="opacity-70">({{ $s['marks'] }})</span>@endif</a>
            @endforeach
        </nav>

        @if ($html)
            @if (\App\Support\Lang::bilingual($meta))<x-lang-toggle class="mt-4" />@endif
            <article lang="{{ $lang }}" class="content {{ ($meta['exam'] ?? '') !== 'prelim' ? 'content-wrap ' : '' }}mt-6 rounded-lg border border-gray-200 bg-white p-4 shadow-sm sm:p-6 print:border-0 print:p-0 print:shadow-none">
                {!! $html !!}
            </article>
        @else
            <p class="mt-6 rounded-lg border border-dashed border-gray-300 bg-white p-6 text-gray-500">ઉપરથી વિભાગ પસંદ કરો.</p>
        @endif
    </div>
@endsection
