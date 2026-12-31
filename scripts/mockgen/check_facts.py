"""Lists facts whose words or numbers do not appear on the topic page or the revision page of their section."""
import facts, glob, re, sys, os
C = facts.HERE + '/../../content'
norm = lambda s: re.sub(r'[*_`,"\'’‘“”().]', '', s.lower()).translate(str.maketrans('–—-', '   '))
def page(topic):
    s, slug = topic.split('/'); f = [x for x in glob.glob(f'{C}/{s}/*.md') if re.sub(r'^\d+-', '', os.path.basename(x))[:-3] == slug]
    assert f, 'no page ' + topic
    return norm(open(f[0]).read()), norm(open(f'{C}/revision-{s}.md').read())
groups, items = facts.load(); bad = tot = 0
for topic, text in [(g['topic'], f'{a} = {b}') for g in groups for a, b in g['facts']] + [(t, f'{p[0]} => {p[1]}') for t, p in items]:
    if len(sys.argv) > 1 and topic.split('/')[0] not in sys.argv[1:]: continue
    a, b = page(topic); tot += 1; w = [x for x in re.findall(r"[a-z][a-z0-9+/]{2,}|[₹\d][\d ]*\d|\d", norm(text.split('=>')[-1]))]
    miss = [x for x in w if x.strip() not in a and x.strip() not in b]
    if miss: bad += 1; print(topic, '|', text[:110], '| ✗', miss)
print(tot, 'facts,', bad, 'with a word not on the site')
