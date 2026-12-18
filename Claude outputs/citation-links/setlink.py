#!/usr/bin/env python3
"""setlink.py <id> <url|none|skip>  — record an answer in queue.json, write source: into the record, print the next item."""
import json,re,sys,os
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Q=os.path.join(ROOT,'Claude outputs','citation-links','queue.json')
q=json.load(open(Q))
if len(sys.argv)==3:
    rid,val=sys.argv[1],sys.argv[2]
    r=next(x for x in q if x['id']==rid)
    if val.startswith('http'):
        p=os.path.join(ROOT,r['file']); t=open(p,encoding='utf-8').read()
        he=t.index('\n---',3); head=t[:he]
        if re.search(r'^source:.*$',head,re.M): head=re.sub(r'^source:.*$',lambda m:'source: '+val,head,count=1,flags=re.M)
        else:
            m=re.search(r'^criteria:.*\n',head+'\n',re.M); h=head+'\n'
            head=(h[:m.end()]+'source: '+val+'\n'+h[m.end():])[:-1]
        open(p,'w',encoding='utf-8').write(head+t[he:])
    r['done']=val; json.dump(q,open(Q,'w'),indent=1); print('saved',rid,'->',val[:60])
left=[x for x in q if not x['done']]
print('done',sum(1 for x in q if x['done']),'of',len(q))
if left:
    n=left[0]; print(json.dumps({k:n[k] for k in('id','type','title','cite','date','doc','old')},ensure_ascii=False,indent=1))
