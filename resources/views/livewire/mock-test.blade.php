<div x-data="{
        left: {{ $secondsLeft }},
        init() { this.tick = setInterval(() => { if (--this.left <= 0) { clearInterval(this.tick); $wire.submit(); } }, 1000); if (this.left <= 0) $wire.submit(); },
        get clock() { const m = Math.floor(this.left / 60), s = this.left % 60; return m + ':' + String(s).padStart(2, '0'); }
     }">
    <div class="sticky top-[53px] z-10 -mx-4 mb-4 flex items-center justify-between border-b border-gray-200 bg-white/95 px-4 py-2 lg:top-0">
        <div>
            <div class="font-semibold">{{ $mock->title }}</div>
            <div class="text-xs text-gray-500">જવાબ આપ્યા: {{ count($answers) }} / {{ count($mock->questions) }}</div>
        </div>
        <div class="flex items-center gap-3">
            <span class="font-mono text-lg" :class="left < 300 ? 'text-rose-600' : 'text-gray-800'" x-text="clock"></span>
            <button type="button" wire:click="submit" wire:confirm="ટેસ્ટ સબમિટ કરવો છે?"
                    class="rounded-md bg-emerald-600 px-3 py-1.5 text-sm font-medium text-white hover:bg-emerald-700">સબમિટ</button>
        </div>
    </div>

    <p class="mb-4 text-sm text-gray-500">વિકલ્પ પર ટેપ કરો. ફરી ટેપ કરવાથી જવાબ ખાલી થશે (ખાલી = 0 ગુણ).</p>

    @php($lastSection = null)
    <div class="space-y-3">
        @foreach ($mock->questions as $i => $q)
            @if ($q['section'] !== $lastSection)
                @php($lastSection = $q['section'])
                <h2 class="pt-4 text-lg font-bold text-emerald-800">{{ $sections[$q['section']]['title_gu'] ?? $q['section'] }}</h2>
            @endif
            <div class="rounded-lg border border-gray-200 bg-white p-4 shadow-sm" wire:key="m{{ $i }}">
                <p class="font-medium whitespace-pre-line"><span class="text-gray-400">{{ $i + 1 }}.</span> {{ $q['question'] }}</p>
                <div class="mt-3 grid gap-2 sm:grid-cols-2">
                    @foreach ($q['options'] as $k => $opt)
                        @php($letter = chr(65 + $k))
                        <button type="button" wire:click="choose({{ $i }}, '{{ $letter }}')"
                                class="rounded-md border px-3 py-2 text-left {{ ($answers[$i] ?? null) === $letter ? 'border-emerald-500 bg-emerald-50 font-medium' : 'border-gray-300 hover:border-emerald-400' }}">
                            <span class="font-semibold">{{ $letter }}.</span> {{ $opt }}
                        </button>
                    @endforeach
                </div>
            </div>
        @endforeach
    </div>

    <button type="button" wire:click="submit" wire:confirm="ટેસ્ટ સબમિટ કરવો છે?"
            class="mt-6 w-full rounded-md bg-emerald-600 px-4 py-3 font-medium text-white hover:bg-emerald-700">ટેસ્ટ સબમિટ કરો</button>
</div>
