@extends('layouts.app', ['title' => 'ફરી વાંચો'])
@section('content')
    <h1 class="text-2xl font-bold">ફરી વાંચવાના વિષય <span class="text-lg font-normal text-gray-400">(Revision list)</span></h1>
    @if ($items->isEmpty())
        <p class="mt-6 rounded-lg border border-dashed border-gray-300 bg-white p-6 text-gray-500">
            હજુ કોઈ વિષય માર્ક નથી. વિષયના પાના પર “☆ ફરી વાંચવા માર્ક કરો” દબાવો.</p>
    @else
        <ul class="mt-6 space-y-2">
            @foreach ($items as $r)
                <li><a href="{{ $r->topic->url() }}" class="block rounded-lg border border-gray-200 bg-white px-4 py-3 shadow-sm hover:border-emerald-300">
                    {{ $r->topic->title_gu }}
                    <span class="block text-sm text-gray-500">{{ $sections[$r->topic->section]['title_gu'] ?? '' }} · {{ $r->topic->title_en }}</span>
                </a></li>
            @endforeach
        </ul>
    @endif
@endsection
