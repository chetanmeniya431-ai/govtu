@extends('layouts.app', ['title' => 'અભ્યાસક્રમ ચેકલિસ્ટ'])
@section('content')
    <a href="{{ route('exam', $exam['slug']) }}" class="text-sm text-emerald-700 hover:underline">← {{ $exam['title_gu'] }}</a>
    <h1 class="mt-2 text-2xl font-bold">અભ્યાસક્રમ ચેકલિસ્ટ <span class="text-lg font-normal text-gray-400">(Official syllabus)</span></h1>
    <p class="mt-2 text-gray-600">જાહેરાત {{ $exam['notice'] }} ના પરિશિષ્ટ (Annexure-I) ની દરેક લાઇન અને તેને આવરી લેતા પાના. લિંક પર ટેપ કરી સીધું વાંચો.</p>

    @php($lastPart = null)
    @foreach ($syllabus as $g)
        @php($lang = \App\Support\Lang::of($sections[$g['section']]))
        @if ($g['part'] !== $lastPart)
            @php($lastPart = $g['part'])
            <div class="mt-8 flex flex-wrap items-center justify-between gap-2 border-b border-emerald-200 pb-1">
                <h2 class="text-xl font-bold text-emerald-800">{{ \App\Support\Lang::title($exam['parts'][$lastPart], $lang) }} <span class="text-base font-normal text-gray-500">({{ $exam['parts'][$lastPart]['marks'] }} {{ $lang === 'en' ? 'marks' : 'ગુણ' }})</span></h2>
                @if (\App\Support\Lang::bilingual($sections[$g['section']]))<x-lang-toggle />@endif
            </div>
        @endif
        <h3 class="mt-6 font-bold">
            <a href="{{ route('section', $g['section']) }}" class="hover:text-emerald-700">{{ \App\Support\Lang::title($g, $lang) }}</a>
            <span class="font-normal text-gray-500">({{ $lang === 'en' ? $g['title_gu'] : $g['title_en'] }}{{ $sections[$g['section']]['marks'] ? ' · '.$sections[$g['section']]['marks'].' ગુણ' : '' }})</span></h3>
        <ol class="mt-2 space-y-2">
            @foreach ($g['items'] as $item)
                <li class="rounded-lg border border-gray-200 bg-white px-4 py-3 text-sm shadow-sm">
                    <div><span class="text-gray-400">{{ $item['no'] }}.</span> <span class="font-medium">{{ $item['en'] }}</span>
                        @if (! empty($item['gu']))<span class="block text-gray-500">{{ $item['gu'] }}</span>@endif</div>
                    <div class="mt-1.5 flex flex-wrap gap-1.5">
                        @foreach ($item['pages'] as $p)
                            @php($t = $topics[$p] ?? null)
                            @if ($t)
                                <a href="{{ route('topic', explode('/', $p)) }}" class="rounded-full bg-emerald-50 px-2.5 py-0.5 text-emerald-800 hover:bg-emerald-100">{{ \App\Support\Lang::title($t, $lang) }}</a>
                            @else
                                <span class="rounded-full bg-gray-100 px-2.5 py-0.5 text-gray-500">{{ $p }} — તૈયાર થાય છે</span>
                            @endif
                        @endforeach
                    </div>
                </li>
            @endforeach
        </ol>
    @endforeach
@endsection
