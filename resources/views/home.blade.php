@extends('layouts.app')
@section('content')
    <h1 class="text-2xl font-bold">GSSSB વર્ગ-3 પ્રિલિમ પરીક્ષા</h1>
    <p class="mt-2 text-gray-600">150 પ્રશ્ન · 120 મિનિટ · ખોટા જવાબ પર −0.25 · કેલ્ક્યુલેટર નહીં.
        અહીં ફક્ત નિશ્ચિત અભ્યાસક્રમ: તર્ક, ગણિત, અંગ્રેજી, ગુજરાતી (150 માંથી 120 ગુણ).</p>

    <div class="mt-6 grid gap-3 sm:grid-cols-2">
        @foreach ($sections as $s)
            <a href="{{ route('section', $s['slug']) }}" class="rounded-lg border border-gray-200 bg-white p-4 shadow-sm hover:border-emerald-300">
                <div class="flex items-baseline justify-between gap-2">
                    <span class="font-semibold">{{ $s['title_gu'] }}</span>
                    <span class="text-sm text-emerald-700">{{ $s['marks'] ? $s['marks'].' ગુણ' : 'સહાયક' }}</span>
                </div>
                <div class="text-sm text-gray-500">{{ $s['title_en'] }} · {{ $counts[$s['slug']] ?? 0 }} વિષય</div>
            </a>
        @endforeach
    </div>

    <div class="mt-6 flex flex-wrap gap-3">
        <a href="{{ route('cheat-sheet') }}" class="rounded-md bg-emerald-600 px-4 py-2 font-medium text-white hover:bg-emerald-700">ચીટ શીટ જુઓ</a>
        <a href="{{ route('mocks') }}" class="rounded-md border border-emerald-600 px-4 py-2 font-medium text-emerald-700 hover:bg-emerald-50">મોક ટેસ્ટ આપો</a>
    </div>
@endsection
