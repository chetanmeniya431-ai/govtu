<?php

namespace App\Livewire;

use App\Models\Revision;
use App\Support\CurrentUser;
use Livewire\Attributes\Locked;
use Livewire\Component;

class RevisionToggle extends Component
{
    #[Locked]
    public int $topicId;

    public bool $marked = false;

    public function mount(int $topicId): void
    {
        $this->topicId = $topicId;
        $this->marked = Revision::where(['user_id' => CurrentUser::get()->id, 'topic_id' => $topicId])->exists();
    }

    public function toggle(): void
    {
        $where = ['user_id' => CurrentUser::get()->id, 'topic_id' => $this->topicId];
        $this->marked ? Revision::where($where)->delete() : Revision::firstOrCreate($where);
        $this->marked = ! $this->marked;
    }

    public function render()
    {
        return view('livewire.revision-toggle');
    }
}
