<?php

use App\Http\Controllers\PageController;
use App\Livewire\MockTest;
use Illuminate\Support\Facades\Route;

Route::get('/', [PageController::class, 'home'])->name('home');
Route::get('/cheat-sheet', [PageController::class, 'cheatSheet'])->name('cheat-sheet');
Route::get('/revision/{section?}', [PageController::class, 'revision'])->name('revision');
Route::get('/mock', [PageController::class, 'mocks'])->name('mocks');
Route::get('/mock/{slug}', MockTest::class)->name('mock');
Route::get('/mock-result/{attempt}', [PageController::class, 'mockResult'])->name('mock-result');
$sections = array_column(config('tutor.sections'), 'slug');
Route::get('/{section}', [PageController::class, 'section'])->whereIn('section', $sections)->name('section');
Route::get('/{section}/{slug}', [PageController::class, 'topic'])->whereIn('section', $sections)->name('topic');
