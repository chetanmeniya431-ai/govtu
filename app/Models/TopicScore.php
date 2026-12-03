<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class TopicScore extends Model
{
    protected $guarded = [];

    protected $casts = ['answers' => 'array'];
}
