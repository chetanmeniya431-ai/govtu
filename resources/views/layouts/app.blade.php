@php
    use App\Support\Exams;
    use App\Support\Lang;
    $navExam = Exams::current();
    $navExamMeta = Exams::get($navExam);
    $navSections = Exams::sections($navExam);
    $navTopics = \App\Models\Topic::whereIn('section', $navSections->pluck('slug'))->orderBy('order')
        ->get(['section', 'slug', 'title_gu', 'title_en', 'order'])->groupBy('section');
    $currentSection = request()->route('section');
@endphp
<!DOCTYPE html>
<html lang="gu">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{{ isset($title) ? $title.' · ' : '' }}{{ config('app.name') }}</title>
    @vite(['resources/css/app.css', 'resources/js/app.js'])
    @livewireStyles
</head>
{{-- focus = exam screen: no menu, full width --}}
@php($focus ??= false)
<body class="min-h-screen bg-gray-50 text-gray-900 antialiased" x-data="{ menu: false }">
    @unless ($focus)
    <header class="no-print sticky top-0 z-30 flex items-center gap-3 border-b border-gray-200 bg-white px-4 py-3 lg:hidden">
        <button type="button" @click="menu = !menu" class="rounded-md p-1 text-gray-700 hover:bg-gray-100" aria-label="મેનુ (Menu)">
            <svg class="h-6 w-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
        </button>
        <a href="{{ route('home') }}" class="font-bold text-emerald-700">GSSSB ટ્યુટર</a>
        <a href="{{ route('exam', $navExam) }}" class="ml-auto truncate text-xs text-gray-500">{{ $navExamMeta['title_gu'] }}</a>
    </header>
    @endunless

    <div class="lg:flex">
        @unless ($focus)
        <aside :class="menu ? 'block' : 'hidden'" class="no-print fixed inset-0 top-[53px] z-20 overflow-y-auto border-r border-gray-200 bg-white p-4 lg:sticky lg:top-0 lg:block lg:h-screen lg:w-72 lg:shrink-0">
            <a href="{{ route('home') }}" class="mb-3 hidden text-lg font-bold text-emerald-700 lg:block">GSSSB ટ્યુટર</a>
            {{-- Exam switcher --}}
            <div class="mb-4 grid grid-cols-2 gap-1 rounded-lg bg-gray-100 p-1 text-xs">
                @foreach (Exams::all() as $exSlug => $ex)
                    <a href="{{ route('exam', $exSlug) }}" title="{{ $ex['title_en'] }}"
                       class="rounded-md px-2 py-1.5 text-center leading-snug {{ $navExam === $exSlug ? 'bg-white font-semibold text-emerald-700 shadow-sm' : 'text-gray-600 hover:text-emerald-700' }}">{{ $exSlug === 'ta' ? 'ટેક્નિકલ આસિસ્ટન્ટ' : 'પ્રિલિમ' }}</a>
                @endforeach
            </div>
            <nav class="space-y-1 text-sm">
                <a href="{{ route('exam', $navExam) }}" class="block rounded-md px-2 py-1.5 font-medium hover:bg-emerald-50">🏠 પરીક્ષા વિશે (Overview)</a>
                @if ($navExamMeta['syllabus'])
                    <a href="{{ route('syllabus', $navExam) }}" class="block rounded-md px-2 py-1.5 font-medium hover:bg-emerald-50">✅ અભ્યાસક્રમ ચેકલિસ્ટ (Syllabus)</a>
                @endif
                <a href="{{ route('cheat-sheet') }}" class="block rounded-md px-2 py-1.5 font-medium hover:bg-emerald-50">📄 ચીટ શીટ (Cheat sheet)</a>
                <a href="{{ route('exam-mocks', $navExam) }}" class="block rounded-md px-2 py-1.5 font-medium hover:bg-emerald-50">⏱ મોક ટેસ્ટ (Mock test)</a>
                <a href="{{ route('revision') }}" class="block rounded-md px-2 py-1.5 font-medium hover:bg-emerald-50">🔁 છેલ્લી રિવિઝન (Revision)</a>
                @if ($navExamMeta['formulas'] ?? null)
                    <a href="{{ route('formulas', $navExam) }}" class="block rounded-md px-2 py-1.5 font-medium hover:bg-emerald-50">🧮 ફક્ત સૂત્ર (Formulas)</a>
                @endif
                <div class="my-3 border-t border-gray-100"></div>
                @php($lastPart = null)
                @foreach ($navSections as $s)
                    @php($navLang = Lang::of($s))
                    @if (($s['part'] ?? null) !== $lastPart)
                        @php($lastPart = $s['part'] ?? null)
                        @if ($lastPart)
                            <div class="px-2 pt-3 pb-1 text-xs font-bold tracking-wide text-gray-400">{{ Lang::title($navExamMeta['parts'][$lastPart], $navLang) }} · {{ $navExamMeta['parts'][$lastPart]['marks'] }} {{ $navLang === 'en' ? 'marks' : 'ગુણ' }}</div>
                            @if (Lang::bilingual($s))<x-lang-toggle class="mx-2 mb-1" />@endif
                        @endif
                    @endif
                    <div x-data="{ open: @js($currentSection === $s['slug']) }">
                        <button type="button" @click="open = !open" class="flex w-full items-center justify-between rounded-md px-2 py-1.5 text-left font-semibold hover:bg-gray-50 {{ $currentSection === $s['slug'] ? 'text-emerald-700' : '' }}">
                            <span>{{ Lang::title($s, $navLang) }} @if ($navLang !== 'en')<span class="font-normal text-gray-400">({{ $s['title_en'] }})</span>@endif</span>
                            <span class="text-xs text-gray-400" x-text="open ? '−' : '+'"></span>
                        </button>
                        <div x-show="open" class="ml-2 border-l border-gray-100 pl-2">
                            <a href="{{ route('section', $s['slug']) }}" class="block px-2 py-1 text-gray-500 hover:text-emerald-700">{{ $navLang === 'en' ? 'All topics →' : 'બધા વિષય →' }}</a>
                            @foreach ($navTopics[$s['slug']] ?? [] as $t)
                                <a href="{{ route('topic', [$t->section, $t->slug]) }}"
                                   class="block rounded px-2 py-1 hover:bg-emerald-50 {{ request()->route('slug') === $t->slug && $currentSection === $t->section ? 'bg-emerald-50 font-medium text-emerald-800' : 'text-gray-700' }}">{{ Lang::title($t, $navLang) }}</a>
                            @endforeach
                        </div>
                    </div>
                @endforeach
            </nav>
        </aside>
        @endunless

        <main class="mx-auto w-full {{ $focus ? 'max-w-7xl' : 'max-w-3xl px-4 py-6 lg:py-10' }}">
            {{ $slot ?? '' }}
            @yield('content')
        </main>
    </div>
    @livewireScripts
</body>
</html>
