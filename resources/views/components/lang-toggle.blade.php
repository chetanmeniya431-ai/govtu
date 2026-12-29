{{-- Gujarati / English switch for the whole bilingual part --}}
<div {{ $attributes->merge(['class' => 'no-print inline-flex shrink-0 gap-1 rounded-lg bg-gray-100 p-1 text-sm']) }} role="group" aria-label="ભાષા (Language)">
    @foreach (\App\Support\Lang::ALL as $code => $label)
        <a href="{{ route('language', $code) }}" lang="{{ $code }}" rel="nofollow" @if (\App\Support\Lang::chosen() === $code) aria-current="true" @endif
           class="rounded-md px-3 py-1 {{ \App\Support\Lang::chosen() === $code ? 'bg-white font-semibold text-emerald-700 shadow-sm' : 'text-gray-600 hover:text-emerald-700' }}">{{ $label }}</a>
    @endforeach
</div>
