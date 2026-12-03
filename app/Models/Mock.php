<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Mock extends Model
{
    protected $guarded = [];

    protected $casts = ['questions' => 'array'];
}
