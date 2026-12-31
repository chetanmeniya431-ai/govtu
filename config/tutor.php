<?php

return [
    // Exams on the site. `parts` (optional) = separately scored parts, each with its own pass mark.
    // `syllabus` (optional) = YAML file in content/ that maps every official syllabus line to pages.
    // `formulas` (optional) = Markdown file in content/ with only the formulas (maths and reasoning).
    'exams' => [
        'prelim' => [
            'title_gu' => 'વર્ગ-3 કમ્બાઇન્ડ પ્રિલિમ',
            'title_en' => 'Class-3 Combined Prelim',
            'notice' => '468/2026-27',
            'questions' => 150,
            'minutes' => 120,
            'pass_percent' => 40,
            'summary' => 'તર્ક, ગણિત, અંગ્રેજી, ગુજરાતી (120 ગુણ) + ટૂંકું સામાન્ય જ્ઞાન.',
            'parts' => null,
            'syllabus' => null,
        ],
        'ta' => [
            'title_gu' => 'ટેક્નિકલ આસિસ્ટન્ટ, વર્ગ-3',
            'title_en' => 'Technical Assistant (ICT & e-Governance)',
            'notice' => '456/2026-27',
            'questions' => 210,
            'minutes' => 180,
            'pass_percent' => 40,
            'summary' => 'ભાગ A (90 ગુણ): તર્ક, ગણિત, બંધારણ, વર્તમાન પ્રવાહો, ગદ્ય સમજ. ભાગ B (120 ગુણ): IT વિષયો.',
            'parts' => [
                'A' => ['title_gu' => 'ભાગ A', 'title_en' => 'Part A', 'marks' => 90],
                // tab = the whole part is one tab in a test (its sections have no separate marks)
                // bilingual = pages also exist in English (content-en/), with a language switch
                'B' => ['title_gu' => 'ભાગ B (ટેક્નિકલ)', 'title_en' => 'Part B (Technical)', 'marks' => 120, 'bilingual' => true, 'tab' => 'કમ્પ્યુટર'],
            ],
            'syllabus' => 'ta-syllabus.yaml',
            'formulas' => 'ta-formulas.md',
        ],
    ],

    // The sidebar sections, in display order.
    // `marks` = marks in that exam (0 = support section, null = part of a bigger part, no separate marks in the notice).
    'sections' => [
        ['slug' => 'maths', 'exam' => 'prelim', 'title_gu' => 'ગણિત', 'title_en' => 'Maths', 'marks' => 30],
        ['slug' => 'reasoning', 'exam' => 'prelim', 'title_gu' => 'તાર્કિક કસોટી', 'title_en' => 'Reasoning', 'marks' => 60],
        ['slug' => 'english', 'exam' => 'prelim', 'title_gu' => 'અંગ્રેજી', 'title_en' => 'English', 'marks' => 15],
        ['slug' => 'gujarati', 'exam' => 'prelim', 'title_gu' => 'ગુજરાતી વ્યાકરણ', 'title_en' => 'Gujarati', 'marks' => 15],
        ['slug' => 'gk', 'exam' => 'prelim', 'title_gu' => 'સામાન્ય જ્ઞાન', 'title_en' => 'General Knowledge', 'marks' => 30],
        ['slug' => 'strategy', 'exam' => 'prelim', 'title_gu' => 'પરીક્ષા વ્યૂહરચના', 'title_en' => 'Exam Strategy', 'marks' => 0],

        ['slug' => 'ta-reasoning', 'exam' => 'ta', 'part' => 'A', 'title_gu' => 'તર્ક અને ડેટા અર્થઘટન', 'title_en' => 'Reasoning & DI', 'marks' => 30],
        ['slug' => 'ta-maths', 'exam' => 'ta', 'part' => 'A', 'title_gu' => 'ગાણિતિક યોગ્યતા', 'title_en' => 'Quantitative Aptitude', 'marks' => 30],
        ['slug' => 'ta-constitution', 'exam' => 'ta', 'part' => 'A', 'title_gu' => 'ભારતનું બંધારણ', 'title_en' => 'Constitution', 'marks' => 10],
        ['slug' => 'ta-current-affairs', 'exam' => 'ta', 'part' => 'A', 'title_gu' => 'વર્તમાન પ્રવાહો', 'title_en' => 'Current Affairs', 'marks' => 10],
        ['slug' => 'ta-comprehension', 'exam' => 'ta', 'part' => 'A', 'title_gu' => 'ગદ્ય સમજ', 'title_en' => 'Comprehension', 'marks' => 10],
        ['slug' => 'ta-programming', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'પ્રોગ્રામિંગ અને ડેટા સ્ટ્રક્ચર્સ', 'title_en' => 'Programming & DS', 'marks' => null],
        ['slug' => 'ta-software-eng', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'સોફ્ટવેર એન્જિનિયરિંગ', 'title_en' => 'Software Engineering', 'marks' => null],
        ['slug' => 'ta-app-dev', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'એપ્લિકેશન ડેવલપમેન્ટ', 'title_en' => 'App Development', 'marks' => null],
        ['slug' => 'ta-database', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'ડેટાબેઝ', 'title_en' => 'Databases', 'marks' => null],
        ['slug' => 'ta-licenses', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'હાર્ડવેર અને લાઇસન્સ', 'title_en' => 'Hardware & Licenses', 'marks' => null],
        ['slug' => 'ta-networks', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'કમ્પ્યુટર નેટવર્ક્સ', 'title_en' => 'Networks', 'marks' => null],
        ['slug' => 'ta-data-analytics', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'ડેટા એનાલિટિક્સ', 'title_en' => 'Data Analytics', 'marks' => null],
        ['slug' => 'ta-data-centre', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'ડેટા સેન્ટર અને ક્લાઉડ', 'title_en' => 'Data Centre', 'marks' => null],
        ['slug' => 'ta-cyber-security', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'સાયબર સિક્યોરિટી', 'title_en' => 'Cyber Security', 'marks' => null],
        ['slug' => 'ta-egovernance', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'ઇ-ગવર્નન્સ', 'title_en' => 'e-Governance', 'marks' => null],
        ['slug' => 'ta-it-initiatives', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'IT/ITeS પહેલો', 'title_en' => 'IT Initiatives', 'marks' => null],
        ['slug' => 'ta-emerging-tech', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'ઉભરતી ટેકનોલોજી', 'title_en' => 'Emerging Tech', 'marks' => null],
        ['slug' => 'ta-ict-trends', 'exam' => 'ta', 'part' => 'B', 'title_gu' => 'ICT વર્તમાન પ્રવાહો', 'title_en' => 'ICT Trends', 'marks' => null],
        ['slug' => 'ta-strategy', 'exam' => 'ta', 'title_gu' => 'પરીક્ષા વ્યૂહરચના', 'title_en' => 'Exam Strategy', 'marks' => 0],
    ],

    'content_path' => base_path('content'),
    'content_en_path' => base_path('content-en'), // English versions, same file names as content/
    'mocks_path' => base_path('mocks'),

    // Marking scheme: both notices (468/2026-27 and 456/2026-27) cut 1/4 mark for a wrong answer.
    'negative_mark' => 0.25,

    'demo_user' => [
        'name' => env('DEMO_USER_NAME', 'Demo Student'),
        'email' => env('DEMO_USER_EMAIL', 'demo@example.com'),
    ],
];
