import json,sys
d=json.load(open(sys.argv[1]))
t=open('/home/claude/leads-html/template.html').read()
data=json.dumps({'date':d['date'],'note':d.get('note',''),'leads':d['leads']},ensure_ascii=False).replace('</','<\\/')
open(sys.argv[2],'w').write(t.replace('__DATE__',d['date']).replace('__DATA__',data))
