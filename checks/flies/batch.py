import os; OUT=os.environ.get('FLIES','.')      # folder with the extracted flies
import json,numpy as np
from scipy.stats import kruskal,spearmanr
M=json.load(open(OUT+'/meta.json')); R=json.load(open(OUT+'/visits.json')); T=np.array([r['tot'] for r in R]); S=T[:,0]/T[:,:2].sum(1); H=T[:,:2].sum(1)/18000
rows=[]
for r,s,h in zip(R,S,H):
    m=M[r['n']]; rows.append((r['n'],m['name'],m['rig'],m['m1'],m['temp'],m['hum'],round(s,2),round(h,1),r['p6']))
for r in rows: print(*r)
for k,nm in ((2,'rig'),(3,'motor')):
    g={}
    for r in rows: g.setdefault(r[k],[]).append(r[6])
    print(nm,{a:(len(b),round(float(np.median(b)),2),sum(v>.5 for v in b)) for a,b in g.items()}, kruskal(*[b for b in g.values() if len(b)>2]) if len(g)>1 else '')
print('temp',spearmanr([r[4] for r in rows],S)); print('order',spearmanr([r[0] for r in rows],S)); print('order vs hours',spearmanr([r[0] for r in rows],H))
