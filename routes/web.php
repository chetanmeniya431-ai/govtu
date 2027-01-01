<?php

use App\Http\Controllers\PageController;
use App\Livewire\MockTest;
use App\Support\Lang;
use Illuminate\Support\Facades\Route;

Route::get('/', [PageController::class, 'home'])->name('home');
$exams = array_keys(config('tutor.exams'));
Route::get('/exam/{exam}', [PageController::class, 'exam'])->whereIn('exam', $exams)->name('exam');
Route::get('/exam/{exam}/syllabus', [PageController::class, 'syllabus'])->whereIn('exam', $exams)->name('syllabus');
Route::get('/exam/{exam}/formulas', [PageController::class, 'formulas'])->whereIn('exam', $exams)->name('formulas');
Route::get('/language/{lang}', [PageController::class, 'language'])->whereIn('lang', array_keys(Lang::ALL))->name('language');
Route::get('/cheat-sheet', [PageController::class, 'cheatSheet'])->name('cheat-sheet');
Route::get('/revision/{section?}', [PageController::class, 'revision'])->name('revision');
Route::get('/exam/{exam}/mock', [PageController::class, 'mocks'])->whereIn('exam', $exams)->name('exam-mocks');
Route::get('/mock', [PageController::class, 'mocks'])->name('mocks');
Route::get('/mock/{slug}', MockTest::class)->name('mock');
Route::get('/mock/{mock:slug}/results', [PageController::class, 'mockResults'])->name('mock-results');
Route::get('/mock-result/{attempt}', [PageController::class, 'mockResult'])->name('mock-result');
$sections = array_column(config('tutor.sections'), 'slug');
Route::get('/{section}', [PageController::class, 'section'])->whereIn('section', $sections)->name('section');
Route::get('/{section}/{slug}', [PageController::class, 'topic'])->whereIn('section', $sections)->name('topic');
