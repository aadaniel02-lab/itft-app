# usage: python3 leads/_tools/build.py leads/<date>.json leads/_tools/out/<date>.html
import json, sys, os
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(sys.argv[1]))
t = open(os.path.join(here, 'template.html')).read()
data = json.dumps({'date': d['date'], 'note': d.get('note', ''), 'leads': d['leads']}, ensure_ascii=False).replace('</', '<\\/')
os.makedirs(os.path.dirname(os.path.abspath(sys.argv[2])), exist_ok=True)
open(sys.argv[2], 'w').write(t.replace('__DATE__', d['date']).replace('__DATA__', data))
