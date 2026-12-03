<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;

class MockAttempt extends Model
{
    protected $guarded = [];

    protected $casts = [
        'answers' => 'array',
        'section_results' => 'array',
        'started_at' => 'datetime',
        'submitted_at' => 'datetime',
    ];

    public function mock(): BelongsTo
    {
        return $this->belongsTo(Mock::class);
    }
}
