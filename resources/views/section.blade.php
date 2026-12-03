@extends('layouts.app', ['title' => $meta['title_gu']])
@section('content')
    <h1 class="text-2xl font-bold">{{ $meta['title_gu'] }} <span class="text-lg font-normal text-gray-400">({{ $meta['title_en'] }})</span></h1>
    @if ($meta['marks'])<p class="mt-1 text-gray-600">પ્રિલિમમાં {{ $meta['marks'] }} ગુણ</p>@endif

    @if ($topics->isEmpty())
        <p class="mt-6 rounded-lg border border-dashed border-gray-300 bg-white p-6 text-gray-500">આ વિભાગના વિષય હજુ તૈયાર થઈ રહ્યા છે.</p>
    @else
        <ol class="mt-6 space-y-2">
            @foreach ($topics as $t)
                <li>
                    <a href="{{ $t->url() }}" class="flex items-center justify-between gap-3 rounded-lg border border-gray-200 bg-white px-4 py-3 shadow-sm hover:border-emerald-300">
                        <span><span class="text-gray-400">{{ $loop->iteration }}.</span> {{ $t->title_gu }}
                            <span class="block text-sm text-gray-500">{{ $t->title_en }}</span></span>
                    </a>
                </li>
            @endforeach
        </ol>
    @endif
@endsection
