<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Topic extends Model
{
    protected $guarded = [];

    protected $casts = ['mcqs' => 'array'];

    public function url(): string
    {
        return route('topic', [$this->section, $this->slug]);
    }
}
