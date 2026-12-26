@extends('layouts.app')
@section('content')
    <h1 class="text-2xl font-bold">GSSSB પરીક્ષા ટ્યુટર</h1>
    <p class="mt-2 text-gray-600">તમારી પરીક્ષા પસંદ કરો. દરેક પરીક્ષાનો અલગ અભ્યાસક્રમ, રિવિઝન અને મોક ટેસ્ટ છે.</p>

    <div class="mt-6 grid gap-4">
        @foreach ($exams as $e)
            <div class="rounded-lg border border-gray-200 bg-white p-5 shadow-sm">
                <a href="{{ route('exam', $e['slug']) }}" class="text-xl font-bold text-emerald-800 hover:underline">{{ $e['title_gu'] }}</a>
                <div class="text-sm text-gray-500">{{ $e['title_en'] }} · જાહેરાત {{ $e['notice'] }}</div>
                <p class="mt-2">{{ $e['questions'] }} પ્રશ્ન · {{ $e['minutes'] }} મિનિટ · ખોટા જવાબ પર −0.25 · કેલ્ક્યુલેટર નહીં</p>
                <p class="text-gray-600">{{ $e['summary'] }}</p>
                <div class="mt-4 flex flex-wrap gap-2 text-sm">
                    <a href="{{ route('exam', $e['slug']) }}" class="rounded-md bg-emerald-600 px-4 py-2 font-medium text-white hover:bg-emerald-700">શરૂ કરો ({{ $e['topics'] }} વિષય)</a>
                    @if ($e['syllabus'])
                        <a href="{{ route('syllabus', $e['slug']) }}" class="rounded-md border border-emerald-600 px-4 py-2 font-medium text-emerald-700 hover:bg-emerald-50">અભ્યાસક્રમ</a>
                    @endif
                    @if ($e['mocks'])<span class="self-center text-gray-500">{{ $e['mocks'] }} મોક ટેસ્ટ</span>@endif
                </div>
            </div>
        @endforeach
    </div>
@endsection
