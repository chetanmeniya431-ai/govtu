<button type="button" wire:click="toggle"
        class="shrink-0 rounded-md border px-3 py-1.5 text-sm font-medium {{ $marked ? 'border-amber-400 bg-amber-50 text-amber-800' : 'border-gray-300 bg-white text-gray-700 hover:bg-gray-50' }}">
    {{ $marked ? '★ ફરી વાંચવાનું છે' : '☆ ફરી વાંચવા માર્ક કરો' }}
</button>
