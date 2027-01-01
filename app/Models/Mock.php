<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Mock extends Model
{
    protected $guarded = [];

    protected $casts = ['questions' => 'array'];

    /** Questions starting with "(ઉપરનો ફકરો)" / "(Passage above)" get their passage again: [question index => passage]. */
    public function passages(): array
    {
        $out = [];
        $passage = null;
        foreach ($this->questions as $i => $q) {
            if (preg_match('/^\((ઉપરનો ફકરો|Passage above)\)/u', $q['question'])) {
                $out[$i] = $passage;
            } elseif (($end = strrpos($q['question'], "\n\n")) !== false) {
                $passage = substr($q['question'], 0, $end);
            }
        }

        return $out;
    }
}
