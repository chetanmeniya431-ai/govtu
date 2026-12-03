@extends('layouts.app', ['title' => 'ચીટ શીટ'])
@section('content')
    <div class="cheat">
        <div class="no-print mb-4 flex flex-wrap items-center justify-between gap-3">
            <h1 class="text-2xl font-bold">ઝડપી ગણતરી ચીટ શીટ</h1>
            <button type="button" onclick="window.print()" class="rounded-md bg-emerald-600 px-4 py-2 text-sm font-medium text-white hover:bg-emerald-700">🖨 પ્રિન્ટ (A4)</button>
        </div>
        <article class="content rounded-lg border border-gray-200 bg-white p-4 shadow-sm print:border-0 print:p-0 print:shadow-none">
            {!! $html !!}
        </article>
    </div>
@endsection
