{{-- One result: marks and pass / fail (per part when the exam has parts). Needs $score, $parts, $total, $exam, $fmt. --}}
<p class="mt-2 text-3xl font-bold text-emerald-700">{{ $fmt($score) }} <span class="text-lg text-gray-500">/ {{ $total }}</span></p>
@if ($parts->isNotEmpty())
    <div class="mt-3 grid gap-3 sm:grid-cols-2">
        @foreach ($parts as $p)
            <div class="rounded-lg border p-3 {{ $p['pass'] ? 'border-emerald-300 bg-emerald-50' : 'border-rose-300 bg-rose-50' }}">
                <div class="font-semibold">{{ $p['title_gu'] }}: {{ $fmt($p['score']) }} / {{ $p['total'] }}</div>
                <div class="text-sm {{ $p['pass'] ? 'text-emerald-700' : 'text-rose-700' }}">{{ $p['pass'] ? '✔ પાસ' : '✘ નાપાસ' }} — ઓછામાં ઓછા {{ $fmt($p['need']) }} જોઈએ ({{ $exam['pass_percent'] }}%)</div>
            </div>
        @endforeach
    </div>
    <p class="mt-2 text-sm text-gray-600">{{ $parts->every('pass') ? '✔ દરેક ભાગમાં પાસ' : '✘ દરેક ભાગમાં અલગથી '.$exam['pass_percent'].'% લાવવા ફરજિયાત છે' }}</p>
@else
    <p class="text-sm text-gray-600">{{ $score >= $exam['pass_percent'] / 100 * $total ? '✔ '.$exam['pass_percent'].'% પાસ ગુણ ઉપર' : '✘ '.$exam['pass_percent'].'% થી ઓછું' }}</p>
@endif
