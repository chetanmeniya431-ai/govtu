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
        'timeout_results' => 'array',
        'started_at' => 'datetime',
        'paused_at' => 'datetime',
        'submitted_at' => 'datetime',
    ];

    /** Time left in the test. It stands still while the test is paused. */
    public function secondsLeft(): int
    {
        $deadline = $this->started_at->copy()->addMinutes($this->mock->minutes);

        return max(0, (int) ceil(($this->paused_at ?? now())->diffInSeconds($deadline, false)));
    }

    public function mock(): BelongsTo
    {
        return $this->belongsTo(Mock::class);
    }
}
