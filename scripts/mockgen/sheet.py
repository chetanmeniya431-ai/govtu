"""Contact sheet of figure questions: python3 sheet.py out.html module..."""
import sys, importlib, core
for m in sys.argv[2:]: importlib.import_module(m)
h = '<meta charset=utf8><style>body{font:13px sans-serif;display:flex;flex-wrap:wrap}div{width:430px;padding:8px;border:1px solid #ccc}</style>'
for t in core.TYPES:
    if 'fn' not in t: continue
    for i in range(3):
        d = core.make(t, i)
        if 'figure' in d: h += f"<div>{t['key']} {d['question']}<br>{d['figure']}<br>{' | '.join(d['options'])} → <b>{d['answer']}</b> {d['reason']}</div>"
open(sys.argv[1], 'w').write(h)
