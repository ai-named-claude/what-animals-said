import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))  # python3 four-hens.py S1.xlsx (file S1 of Dixon and others 2014)
from xlsx import rows
from collections import defaultdict
W=rows(sys.argv[1])["watertests"]; H=W[0]; D=[dict(zip(H,r)) for r in W[1:] if r and r[0] is not None]
b=defaultdict(dict); tr={}
for d in D: b[d["birdid!"]][int(d["testno"])]=d; tr[d["birdid!"]]=d["feedtrt!"]
ok=lambda d:d.get("success!")=="Y"
nv=[i for i in b if not any(ok(x) for x in b[i].values())]
print('never crossed',len(nv),{t:sum(tr[i]==t for i in nv) for t in ('1R','2R','3R')})
for i in nv:
    wet=[k for k in range(1,9) if (b[i][k]["durtimetotalrunway"] or 0)>0]; ramp=[k for k in range(1,9) if (b[i][k]["frqsr"] or 0)>0]
    print(tr[i],i,'entered the runway in tests',wet,'seconds',[round(b[i][k]["durtimetotalrunway"]) for k in wet],'left platform in tests',ramp)
n=sum(any((b[i][k]["durtimetotalrunway"] or 0)>0 for k in range(1,9)) for i in nv if tr[i]!='1R'); print('better fed never crossed but walked into the water at least once:',n)
print('test 1: into the water and not across', {t:sum((b[i][1]["durtimetotalrunway"] or 0)>0 and not ok(b[i][1]) for i in b if tr[i]==t) for t in ('1R','2R','3R')})
