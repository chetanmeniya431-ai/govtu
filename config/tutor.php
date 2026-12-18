<?php

return [
    // The sidebar sections, in display order. `marks` = Prelim marks (0 = support section).
    'sections' => [
        ['slug' => 'maths', 'title_gu' => 'ગણિત', 'title_en' => 'Maths', 'marks' => 30],
        ['slug' => 'reasoning', 'title_gu' => 'તાર્કિક કસોટી', 'title_en' => 'Reasoning', 'marks' => 60],
        ['slug' => 'english', 'title_gu' => 'અંગ્રેજી', 'title_en' => 'English', 'marks' => 15],
        ['slug' => 'gujarati', 'title_gu' => 'ગુજરાતી વ્યાકરણ', 'title_en' => 'Gujarati', 'marks' => 15],
        ['slug' => 'gk', 'title_gu' => 'સામાન્ય જ્ઞાન', 'title_en' => 'General Knowledge', 'marks' => 30],
        ['slug' => 'strategy', 'title_gu' => 'પરીક્ષા વ્યૂહરચના', 'title_en' => 'Exam Strategy', 'marks' => 0],
    ],

    'content_path' => base_path('content'),
    'mocks_path' => base_path('mocks'),

    // Marking scheme from Notice 468/2026-27.
    'negative_mark' => 0.25,

    'demo_user' => [
        'name' => env('DEMO_USER_NAME', 'Demo Student'),
        'email' => env('DEMO_USER_EMAIL', 'demo@example.com'),
    ],
];
