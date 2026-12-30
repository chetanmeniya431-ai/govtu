@extends('layouts.app', ['title' => 'ફક્ત સૂત્ર'])
@section('content')
    <div class="cheat formulas">
        <div class="no-print flex flex-wrap items-center justify-between gap-3">
            <h1 class="text-2xl font-bold">ફક્ત સૂત્ર <span class="text-lg font-normal text-gray-400">(Formulas)</span></h1>
            <button type="button" onclick="window.print()" class="rounded-md bg-emerald-600 px-4 py-2 text-sm font-medium text-white hover:bg-emerald-700">🖨 પ્રિન્ટ (A4)</button>
        </div>
        <p class="no-print mt-2 text-sm text-gray-600">ગણિત અને તર્ક: ફક્ત સૂત્ર અને શું વાપરવું. જે વિષયમાં સૂત્ર નથી તે અહીં નથી. સમજવા માટે વિષયનું નામ દબાવો.</p>
        <article class="content content-wrap mt-6 rounded-lg border border-gray-200 bg-white p-4 shadow-sm sm:p-6 print:border-0 print:p-0 print:shadow-none">
            {!! $html !!}
        </article>
    </div>
@endsection
