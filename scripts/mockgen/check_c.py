"""Runs the C snippets of tech.py in the app container's node (with C integer division) and compares the real output with our answers."""
import core, tech, subprocess, json, re
for t in core.TYPES:
    if t['topic'] == tech.CT:
        for i in range(30): core.make(t, i)
def js(b):
    b = re.sub(r'int a\[\] = \{(.*?)\};\nint \*p = a;', r'let a = [\1];', b)
    b = re.sub(r'\*\(p \+ (\d)\)', r'a[\1]', b).replace('*p', 'a[0]')
    b = re.sub(r'(\w) /= (\w+)', r'\1 = Math.trunc(\1 / \2)', b); b = re.sub(r'\ba / b\b', 'Math.trunc(a / b)', b)
    return re.sub(r'\bint ', 'let ', b)
P = 'const R = [];\n' + '\n'.join('{ let o = ""; const printf = (f, ...v) => { o += f.replace(/%d/g, () => v.shift()); };\n' + js(b) + '\nR.push(o); }' for b, _ in tech.C_ITEMS) + '\nconsole.log(JSON.stringify(R));'
got = json.loads(subprocess.run(['docker', 'compose', 'exec', '-T', 'app', 'node', '-'], input=P.encode(), stdout=subprocess.PIPE, check=True).stdout)
bad = [(b, o, g) for (b, o), g in zip(tech.C_ITEMS, got) if o != g]
print(len(got), 'snippets,', len(bad), 'wrong'); print(bad[:3])
