import sys, importlib, core
for m in sys.argv[1:-1]: importlib.import_module(m)
k = len(core.TYPES); importlib.import_module(sys.argv[-1])
for t in core.TYPES[k:]:
    try:
        x = [core.make(t, i) for i in range(min(10, t['cap']))]
        print(t['key'], len({(z['question'], *sorted(z['options'])) for z in x}), '|', x[0]['question'][:200].replace('\n', '/'), x[0]['options'], x[0]['answer'], '|', x[0]['reason'][:60])
    except Exception as e: print('ERR', t['key'], repr(e))
