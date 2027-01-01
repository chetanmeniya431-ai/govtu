{{-- Computer-based exam screen: section tabs, one question at a time, question palette. The browser keeps the place,
     the visited and the marked questions (localStorage); the server keeps the answers. --}}
<div wire:ignore x-data="{
        left: {{ $secondsLeft }}, paused: @js($paused), over: @js($over), ask: false, busy: false,
        answers: @js((object) $answers),
        tabs: @js($tabs),
        cur: 0, seen: {}, marked: {}, last: {}, palette: false, summary: false, sent: false, queue: Promise.resolve(), unsaved: {},
        key: 'mock-attempt-{{ $attemptId }}',
        init() {
            try { const s = JSON.parse(localStorage.getItem(this.key) || '{}'); this.seen = s.seen || {}; this.marked = s.marked || {}; this.last = s.last || {}; this.cur = s.cur || 0; for (const [i, v] of Object.entries(s.unsaved || {})) { v ? this.answers[i] = v : delete this.answers[i]; this.send(i); } } catch (e) {}
            this.go(this.cur);
            if (!this.paused && !this.over) this.run();
        },
        run() {
            clearInterval(this.tick);
            const end = Date.now() + this.left * 1000;
            this.tick = setInterval(() => { this.left = Math.max(0, Math.round((end - Date.now()) / 1000)); if (this.left <= 0) this.timeUp(); }, 1000);
            if (this.left <= 0) this.timeUp();
        },
        {{-- The server keeps the result of this moment, then the reader may go on. Tried again every second until it has arrived. --}}
        timeUp() {
            if (this.busy || this.sent || this.over) return; this.busy = true; this.palette = this.summary = false;
            this.queue.then(() => $wire.timeUp({ ...this.answers })).then(n => { if (n > 0) return location.reload(); if (n < 0) return this.finish(); if (n === 0) { clearInterval(this.tick); this.over = this.ask = true; } }).catch(() => {}).finally(() => { this.busy = false; });
        },
        {{-- The clock on the server counts, so the screen changes only after the server has answered with the seconds left. --}}
        pause() {
            if (this.busy || this.sent) return; this.busy = true;
            this.queue.then(() => $wire.pause()).then(n => { if (n > 0) { clearInterval(this.tick); this.left = n; this.paused = true; } }).catch(() => {}).finally(() => { this.busy = false; });
        },
        resume() {
            if (this.busy) return; this.busy = true;
            $wire.resume().then(n => { if (typeof n === 'number') { this.left = n; this.paused = false; this.run(); } }).catch(() => {}).finally(() => { this.busy = false; });
        },
        get clock() { const p = n => String(n).padStart(2, '0'); return p(Math.floor(this.left / 3600)) + ':' + p(Math.floor(this.left / 60) % 60) + ':' + p(this.left % 60); },
        get tab() { return this.tabs.find(t => t.qs.includes(this.cur)); },
        get order() { return this.tabs.flatMap(t => t.qs); },
        go(i) {
            this.cur = i; this.seen[i] = true; this.last[this.tab.slug] = i; this.palette = false; this.save(); window.scrollTo(0, 0);
            this.$nextTick(() => { const bar = this.$refs.tabs, on = bar.querySelector('[aria-selected=true]'); if (on) bar.scrollLeft = on.offsetLeft - (bar.clientWidth - on.offsetWidth) / 2; });
        },
        open(t) { this.go(this.last[t.slug] ?? t.qs[0]); },
        step(d) { const o = this.order, n = o[o.indexOf(this.cur) + d]; if (n !== undefined) this.go(n); else if (d > 0) this.summary = true; },
        save() { try { localStorage.setItem(this.key, JSON.stringify({ seen: this.seen, marked: this.marked, last: this.last, cur: this.cur, unsaved: this.unsaved })); } catch (e) {} },
        {{-- Selection is shown at once in the browser; saves go to the server one after another. --}}
        {{-- No answering while the clock stands still, or until the result at time-out is kept. --}}
        get locked() { return this.paused || (this.left <= 0 && !this.over); },
        pick(i, letter) { if (this.locked) return; this.answers[i] === letter ? delete this.answers[i] : this.answers[i] = letter; this.send(i); },
        {{-- An answer stays in localStorage until the server has it, so a reload or a short network loss does not lose it.
            Only `true` from the server counts: Livewire also resolves requests that the browser cancelled. --}}
        send(i) { const v = this.answers[i] ?? null; this.unsaved[i] = v; this.save(); this.queue = this.queue.then(() => this.unsaved[i] === v ? $wire.choose(Number(i), v) : null).then(ok => { if (ok === true && this.unsaved[i] === v) { delete this.unsaved[i]; this.save(); } }).catch(() => {}); },
        clear() { if (this.answers[this.cur]) this.pick(this.cur, this.answers[this.cur]); },
        mark() { this.marked[this.cur] ? delete this.marked[this.cur] : this.marked[this.cur] = true; this.save(); },
        state(i) { const a = !!this.answers[i]; return this.marked[i] ? (a ? 'both' : 'marked') : a ? 'done' : this.seen[i] ? 'blank' : 'new'; },
        count(qs, ...s) { return qs.filter(i => s.includes(this.state(i))).length; },
        look: { new: 'border-gray-300 bg-white text-gray-700', blank: 'border-rose-600 bg-rose-600 text-white', done: 'border-emerald-600 bg-emerald-600 text-white', marked: 'border-violet-600 bg-violet-600 text-white', both: 'border-violet-600 bg-violet-600 text-white ring-2 ring-emerald-400 ring-offset-1' },
        finish() { if (this.sent) return; this.sent = true; clearInterval(this.tick); this.queue.then(() => $wire.submit({ ...this.answers })).then(() => { try { localStorage.removeItem(this.key); } catch (e) {} }).catch(() => { this.sent = false; }); }
     }">

    <div class="sticky top-0 z-20 border-b border-gray-200 bg-white">
        <div class="flex items-center justify-between gap-3 px-4 py-2">
            <div class="min-w-0">
                <div class="truncate font-semibold">{{ $mock->title }}</div>
                <a href="{{ route('exam-mocks', $mock->exam) }}" class="text-xs text-gray-500 hover:underline">← બહાર નીકળો (<span x-text="over ? 'જવાબ સેવ રહેશે' : paused ? 'સમય રોકેલો છે' : 'સમય ચાલુ રહેશે'">સમય ચાલુ રહેશે</span>)</a>
            </div>
            <div class="flex shrink-0 items-center gap-3">
                <div class="text-right leading-tight"><div class="text-xs" :class="paused ? 'font-semibold text-amber-700' : 'text-gray-500'" x-text="over ? 'સમય પૂરો' : paused ? 'સમય રોકેલો' : 'બાકી સમય'">બાકી સમય</div>
                    <div class="font-mono text-lg font-semibold" :class="left < 300 ? 'text-rose-600' : 'text-gray-800'" x-text="clock"></div></div>
                <button type="button" x-show="!over" @click="paused ? resume() : pause()" :disabled="busy" :aria-label="paused ? 'ચાલુ કરો' : 'રોકો'"
                        class="whitespace-nowrap rounded-md border px-3 py-1.5 text-sm font-medium disabled:opacity-50" :class="paused ? 'border-amber-500 bg-amber-500 text-white' : 'border-gray-300 text-gray-700 hover:border-emerald-400'"
                        ><span x-text="paused ? '▶' : '⏸'">⏸</span> <span class="hidden sm:inline" x-text="paused ? 'ચાલુ કરો' : 'રોકો'">રોકો</span></button>
                <button type="button" @click="summary = true" class="rounded-md bg-emerald-600 px-3 py-1.5 text-sm font-medium text-white hover:bg-emerald-700">સબમિટ</button>
            </div>
        </div>
        {{-- Section tabs: any section, any time --}}
        <div x-ref="tabs" role="tablist" aria-label="વિભાગ" class="relative flex gap-1.5 overflow-x-auto border-t border-gray-100 bg-gray-50 px-4 py-2 lg:flex-wrap">
            @php($part = null)
            @foreach ($tabs as $n => $t)
                @if ($t['part'] !== $part)
                    @php($part = $t['part'])
                    <span class="shrink-0 self-center px-1 text-xs font-bold text-gray-500">{{ $part }}</span>
                @endif
                <button type="button" role="tab" @click="open(tabs[{{ $n }}])" :aria-selected="tab.slug === '{{ $t['slug'] }}'"
                        class="shrink-0 whitespace-nowrap rounded-md border px-2.5 py-1 text-sm"
                        :class="tab.slug === '{{ $t['slug'] }}' ? 'border-emerald-600 bg-emerald-600 font-semibold text-white' : 'border-gray-300 bg-white text-gray-700 hover:border-emerald-400'">
                    {{ $t['title'] }} <span class="text-xs opacity-80"><span x-text="count(tabs[{{ $n }}].qs, 'done', 'both')">0</span>/{{ count($t['qs']) }}</span>
                </button>
            @endforeach
        </div>
    </div>

    <div class="lg:grid lg:grid-cols-[1fr_20rem]">
        <section class="px-4 pt-4 pb-40 lg:pb-28">
            @foreach ($mock->questions as $i => $q)
                <div x-show="cur === {{ $i }}" x-cloak id="q{{ $i }}">
                    <div class="mb-3 flex items-center justify-between border-b border-gray-200 pb-2">
                        <h2 class="font-bold text-emerald-800">પ્રશ્ન {{ $i + 1 }}</h2>
                        <span class="text-xs text-gray-500">સાચો +1 · ખોટો −{{ config('tutor.negative_mark') }} · ખાલી 0</span>
                    </div>
                    @isset($passages[$i])<div class="mb-4 max-h-80 overflow-y-auto rounded-md border border-gray-200 bg-white p-3 whitespace-pre-wrap">{{ $passages[$i] }}</div>@endisset
                    <p class="font-medium whitespace-pre-wrap">{{ $q['question'] }}</p>
                    @isset($q['figure'])<div class="mt-3 overflow-x-auto text-gray-800">{!! $q['figure'] !!}</div>@endisset
                    <div class="mt-4 space-y-2">
                        @foreach ($q['options'] as $k => $opt)
                            @php($letter = chr(65 + $k))
                            <button type="button" @click="pick({{ $i }}, '{{ $letter }}')" :disabled="locked" :aria-pressed="answers[{{ $i }}] === '{{ $letter }}'"
                                    class="flex w-full items-start gap-3 rounded-md border px-3 py-2 text-left disabled:cursor-not-allowed disabled:opacity-60"
                                    :class="answers[{{ $i }}] === '{{ $letter }}' ? 'border-emerald-500 bg-emerald-50 font-medium' : 'border-gray-300 bg-white hover:border-emerald-400'">
                                <span class="mt-1.5 h-4 w-4 shrink-0 rounded-full border-2" :class="answers[{{ $i }}] === '{{ $letter }}' ? 'border-emerald-600 bg-emerald-600 shadow-[inset_0_0_0_2px_white]' : 'border-gray-400'"></span>
                                <span><span class="font-semibold">{{ $letter }}.</span> {{ $opt }}</span>
                            </button>
                        @endforeach
                    </div>
                </div>
            @endforeach
        </section>

        {{-- Question palette: beside the question on a computer, a sheet on a phone --}}
        <aside :class="palette ? 'fixed inset-0 z-40 overflow-y-auto' : 'hidden lg:block'" class="border-l border-gray-200 bg-white p-4 lg:static lg:pb-28">
            <div class="mb-3 flex items-center justify-between">
                <h2 class="font-bold text-emerald-800" x-text="tab.title"></h2>
                <button type="button" @click="palette = false" class="rounded-md border border-gray-300 px-3 py-1 text-sm lg:hidden">બંધ કરો ✕</button>
            </div>
            <div class="grid grid-cols-6 gap-2 lg:grid-cols-5">
                <template x-for="i in tab.qs" :key="i">
                    <button type="button" @click="go(i)" class="h-10 rounded-md border text-sm font-semibold" :class="[look[state(i)], cur === i ? 'outline-2 outline-offset-2 outline-gray-900' : '']" x-text="i + 1"></button>
                </template>
            </div>
            <ul class="mt-5 space-y-2 text-sm text-gray-700">
                @foreach (['done' => 'જવાબ આપ્યો', 'blank' => 'જોયો, જવાબ નથી આપ્યો', 'new' => 'હજી જોયો નથી', 'marked' => 'ફરી જોવા માર્ક કર્યો', 'both' => 'જવાબ + માર્ક (ગણાશે)'] as $st => $label)
                    <li class="flex items-center gap-2.5"><span class="grid h-7 w-8 shrink-0 place-items-center rounded border text-xs font-semibold" :class="look['{{ $st }}']" x-text="count(tab.qs, '{{ $st }}')"></span>{{ $label }}</li>
                @endforeach
            </ul>
        </aside>
    </div>

    <div class="fixed inset-x-0 bottom-0 z-30 border-t border-gray-200 bg-white px-4 py-2">
        <div class="mx-auto grid max-w-7xl grid-cols-6 gap-2 text-sm font-medium lg:flex">
            <button type="button" @click="mark()" class="col-span-2 rounded-md border border-violet-500 px-3 py-2 text-violet-700" x-text="marked[cur] ? 'માર્ક કાઢો' : 'ફરી જોવા માર્ક'"></button>
            <button type="button" @click="clear()" :disabled="locked" class="disabled:opacity-40 col-span-2 rounded-md border border-gray-300 px-3 py-2 text-gray-700">જવાબ ભૂંસો</button>
            <button type="button" @click="palette = true" class="col-span-2 rounded-md border border-gray-300 px-3 py-2 text-gray-700 lg:hidden">બધા પ્રશ્ન</button>
            <button type="button" @click="step(-1)" :disabled="cur === order[0]" class="col-span-3 rounded-md border border-gray-300 px-4 py-2 text-gray-700 disabled:opacity-40 lg:ml-auto">← પાછળ</button>
            <button type="button" @click="step(1)" class="col-span-3 rounded-md bg-emerald-600 px-4 py-2 text-white hover:bg-emerald-700">સેવ કરી આગળ →</button>
        </div>
    </div>

    {{-- Time is over: go on without a clock, or submit --}}
    <div x-show="ask" x-cloak class="fixed inset-0 z-50 grid place-items-center bg-black/50 p-4" role="dialog" aria-modal="true" aria-label="સમય પૂરો થયો">
        <div class="w-full max-w-md rounded-lg bg-white p-5">
            <h2 class="text-lg font-bold">⏰ સમય પૂરો થયો</h2>
            <p class="mt-2 text-gray-700">અત્યાર સુધીનું પરિણામ સેવ થઈ ગયું છે. <span x-show="order.length > count(order, 'done', 'both')">હજી <strong x-text="order.length - count(order, 'done', 'both')"></strong> પ્રશ્ન બાકી છે.</span></p>
            <p class="mt-2 text-sm text-gray-600">ચાલુ રાખશો તો છેલ્લે બંને પરિણામ દેખાશે: સમય પૂરો થયો ત્યારનું અને છેલ્લું.</p>
            <div class="mt-4 flex flex-wrap justify-end gap-2">
                <button type="button" @click="ask = false; finish()" :disabled="sent" class="rounded-md border border-gray-300 px-4 py-2 disabled:opacity-50">સબમિટ કરો</button>
                <button type="button" @click="ask = false" class="rounded-md bg-emerald-600 px-4 py-2 font-medium text-white hover:bg-emerald-700">▶ ટેસ્ટ ચાલુ રાખો</button>
            </div>
        </div>
    </div>

    {{-- Summary before the final submit --}}
    <div x-show="summary" x-cloak @keydown.escape.window="summary = false" class="fixed inset-0 z-50 overflow-y-auto bg-black/50 p-4" role="dialog" aria-modal="true">
        <div class="mx-auto max-w-2xl rounded-lg bg-white p-4" @click.outside="summary = false">
            <h2 class="mb-3 text-lg font-bold">ટેસ્ટ સબમિટ કરવો છે?</h2>
            <div class="overflow-x-auto"><table class="w-full text-sm">
                <thead class="bg-emerald-50 text-left"><tr><th class="px-2 py-1.5">વિભાગ</th><th class="px-2 py-1.5">કુલ</th><th class="px-2 py-1.5">જવાબ</th><th class="px-2 py-1.5">ખાલી</th><th class="px-2 py-1.5">માર્ક</th></tr></thead>
                <tbody>
                    <template x-for="t in tabs" :key="t.slug">
                        <tr class="border-t border-gray-100"><td class="px-2 py-1.5"><button type="button" class="text-left text-emerald-700 underline" @click="summary = false; open(t)" x-text="t.title"></button></td>
                            <td class="px-2" x-text="t.qs.length"></td><td class="px-2" x-text="count(t.qs, 'done', 'both')"></td><td class="px-2" x-text="t.qs.length - count(t.qs, 'done', 'both')"></td><td class="px-2" x-text="count(t.qs, 'marked', 'both')"></td></tr>
                    </template>
                    <tr class="border-t-2 border-gray-300 font-semibold"><td class="px-2 py-1.5">કુલ</td><td class="px-2" x-text="order.length"></td><td class="px-2" x-text="count(order, 'done', 'both')"></td><td class="px-2" x-text="order.length - count(order, 'done', 'both')"></td><td class="px-2" x-text="count(order, 'marked', 'both')"></td></tr>
                </tbody></table></div>
            <div class="mt-4 flex justify-end gap-2">
                <button type="button" @click="summary = false" class="rounded-md border border-gray-300 px-4 py-2">ટેસ્ટ ચાલુ રાખો</button>
                <button type="button" @click="finish()" :disabled="sent" class="rounded-md bg-emerald-600 px-4 py-2 font-medium text-white hover:bg-emerald-700 disabled:opacity-50">હા, સબમિટ કરો</button>
            </div>
        </div>
    </div>
</div>
