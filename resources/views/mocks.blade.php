@extends('layouts.app', ['title' => 'મોક ટેસ્ટ'])
@section('content')
    <h1 class="text-2xl font-bold">મોક ટેસ્ટ <span class="text-lg font-normal text-gray-400">(Mock test)</span></h1>
    <p class="mt-2 text-gray-600">સાચો +1 · ખોટો −0.25 · ખાલી 0. ઓછામાં ઓછો એક વિકલ્પ કાઢી શકો તો જ અનુમાન કરો.</p>
    <ul class="mt-6 space-y-3">
        @forelse ($mocks as $m)
            <li class="rounded-lg border border-gray-200 bg-white p-4 shadow-sm">
                <div class="flex flex-wrap items-center justify-between gap-3">
                    <div>
                        <div class="font-semibold">{{ $m->title }}</div>
                        <div class="text-sm text-gray-500">{{ count($m->questions) }} પ્રશ્ન · {{ $m->minutes }} મિનિટ</div>
                    </div>
                    <a href="{{ route('mock', $m->slug) }}" class="rounded-md bg-emerald-600 px-4 py-2 text-sm font-medium text-white hover:bg-emerald-700">શરૂ કરો</a>
                </div>
                @foreach ($attempts[$m->id] ?? [] as $a)
                    <a href="{{ route('mock-result', $a) }}" class="mt-2 block text-sm text-emerald-700 hover:underline">
                        {{ $a->submitted_at->format('d-m-Y H:i') }} — સ્કોર {{ rtrim(rtrim(number_format($a->score, 2), '0'), '.') }} / {{ count($m->questions) }}</a>
                @endforeach
            </li>
        @empty
            <li class="text-gray-500">હજુ કોઈ મોક ટેસ્ટ નથી.</li>
        @endforelse
    </ul>
@endsection
