@extends('layouts.app', ['title' => $mock->title.' — બધાં પરિણામ'])
@section('content')
    <a href="{{ route('exam-mocks', $mock->exam) }}" class="text-sm text-emerald-700 hover:underline">← મોક ટેસ્ટ</a>
    <h1 class="mt-2 text-2xl font-bold">{{ $mock->title }} — બધાં પરિણામ</h1>
    <ul class="mt-4 space-y-3">
        @forelse ($attempts as $a)
            <li>
                <a href="{{ route('mock-result', $a) }}" class="flex items-center justify-between gap-3 rounded-lg border border-gray-200 bg-white p-4 shadow-sm hover:bg-emerald-50">
                    <span class="text-sm text-gray-600">{{ $a->submitted_at->format('d-m-Y H:i') }}</span>
                    <span class="text-right font-semibold text-emerald-700">@if ($a->timeout_score !== null)<span class="text-sm font-normal text-gray-600">સમયમાં {{ rtrim(rtrim(number_format($a->timeout_score, 2), '0'), '.') }} · છેલ્લું</span> @endif{{ rtrim(rtrim(number_format($a->score, 2), '0'), '.') }} / {{ count($mock->questions) }} →</span>
                </a>
            </li>
        @empty
            <li class="text-gray-500">હજુ કોઈ પરિણામ નથી.</li>
        @endforelse
    </ul>
    <a href="{{ route('mock', $mock->slug) }}" class="mt-6 inline-block rounded-md bg-emerald-600 px-4 py-2 text-sm font-medium text-white hover:bg-emerald-700">શરૂ કરો</a>
@endsection
