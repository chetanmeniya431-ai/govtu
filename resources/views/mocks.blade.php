@extends('layouts.app', ['title' => 'મોક ટેસ્ટ'])
@section('content')
    @php($headings = [
        'section' => ['ફક્ત તર્ક + ગણિત', 'Reasoning + Quantitative Aptitude', 'બધી ટેસ્ટ મળીને દરેક વિષયનો દરેક પ્રકાર ઓછામાં ઓછો 3 વાર આવે છે.'],
        'full' => ['આખું પેપર', 'Full paper', null],
    ])
    <h1 class="text-2xl font-bold">{{ $exam['title_gu'] }} — મોક ટેસ્ટ</h1>
    <p class="mt-2 text-gray-600">સાચો +1 · ખોટો −0.25 · ખાલી 0. ઓછામાં ઓછો એક વિકલ્પ કાઢી શકો તો જ અનુમાન કરો.</p>
    @if ($groups->count() > 1)
        <div class="mt-4 flex flex-wrap gap-2">
            @foreach ($headings as $scope => $h)
                <a href="#{{ $scope }}" class="rounded-full border border-emerald-600 px-3 py-1 text-sm font-medium text-emerald-700 hover:bg-emerald-50">{{ $h[0] }} ({{ $groups[$scope]->count() }})</a>
            @endforeach
        </div>
    @endif
    @foreach ($headings as $scope => $h)
        @continue(! isset($groups[$scope]))
        <h2 id="{{ $scope }}" class="mt-8 scroll-mt-16 text-lg font-bold text-emerald-800">{{ $h[0] }} <span class="text-sm font-normal text-gray-500">({{ $h[1] }})</span></h2>
        @if ($h[2])<p class="mt-1 text-sm text-gray-600">{{ $h[2] }}</p>@endif
        <ul class="mt-3 grid gap-3 sm:grid-cols-2">
            @foreach ($groups[$scope] as $m)
                <li class="rounded-lg border border-gray-200 bg-white p-4 shadow-sm">
                    <div class="flex items-center justify-between gap-3">
                        <div>
                            <div class="font-semibold">{{ $m->title }}</div>
                            <div class="text-sm text-gray-500">{{ count($m->questions) }} પ્રશ્ન · {{ $m->minutes }} મિનિટ</div>
                        </div>
                        <a href="{{ route('mock', $m->slug) }}" class="shrink-0 rounded-md bg-emerald-600 px-4 py-2 text-sm font-medium text-white hover:bg-emerald-700">{{ $paused->contains($m->id) ? '▶ ફરી ચાલુ કરો' : 'શરૂ કરો' }}</a>
                    </div>
                    @if ($last = ($attempts[$m->id] ?? collect())->first())
                        <div class="mt-3 flex items-center justify-between gap-3 border-t border-gray-100 pt-3 text-sm">
                            <a href="{{ route('mock-result', $last) }}" class="text-emerald-700 hover:underline">છેલ્લું પરિણામ: <strong>{{ rtrim(rtrim(number_format($last->score, 2), '0'), '.') }} / {{ count($m->questions) }}</strong></a>
                            <a href="{{ route('mock-results', $m) }}" class="shrink-0 rounded-md border border-emerald-600 px-3 py-1 font-medium text-emerald-700 hover:bg-emerald-50">બધાં પરિણામ ({{ $attempts[$m->id]->count() }})</a>
                        </div>
                    @endif
                </li>
            @endforeach
        </ul>
    @endforeach
    @if ($groups->isEmpty())
        <p class="mt-6 text-gray-500">હજુ કોઈ મોક ટેસ્ટ નથી.</p>
    @endif
@endsection
