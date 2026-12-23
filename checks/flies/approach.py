import os; OUT=os.environ.get('FLIES','.')      # folder with the extracted flies
import numpy as np,json
from concurrent.futures import ProcessPoolExecutor
from scipy.stats import wilcoxon
import base,visits
F=5
def choose(E,st,gap):
    t=s=0; last=-10**9
    for vs,ve,d in E:
        if vs-last>=gap*F and vs>0 and st[vs]>0:
            if st[vs]==d: t+=1
            else: s+=1
        last=max(last,ve)
    return t,s
def one(m):
    x,y,a,b=base.load(m['n']); st=visits.fill(base.state(base.smooth(a),base.smooth(b))); N=len(x); R={}
    E=[];A=[]
    for d,k in ((1,'disk1'),(2,'disk2')):
        c=m['roi'][k]; r=np.hypot(x-c[0],y-c[1])
        _,vs,ve=visits.visits(r,117,123); E+=[(int(i),int(j),d) for i,j in zip(vs,ve)]
        _,vs,ve=visits.visits(r,146,160); A+=[(int(i),int(j),d) for i,j in zip(vs,ve)]     # near: at the ring
    E.sort();A.sort(); R['arrive']=choose(E,st,60); R['approach']=choose(A,st,60)
    # controls: the turning signal moved by a quarter and by half a period, by whole periods
    for nm,k in (('quarter',752),('half',1505),('3 periods',9030),('10.25 periods',30853)): R['ctl '+nm]=choose(E,np.roll(st,k),60)
    # of the approaches after a minute away: does the fly get on within 30 s (same disc, disc state unchanged)?
    s1=np.array([e[0] for e in E]); d1=np.array([e[2] for e in E]); g={1:[0,0],2:[0,0]}; last=-10**9; dw={1:[],2:[]}
    for vs,ve,d in A:
        if vs-last>=60*F and vs>0 and vs+150<N and st[vs]>0 and st[vs+150]==st[vs]:
            k=1 if st[vs]==d else 2; g[k][1]+=1; g[k][0]+=int(((s1>=vs)&(s1<=vs+150)&(d1==d)).any())
        last=max(last,ve)
    R['on turn']=tuple(g[1]); R['on still']=tuple(g[2])
    # switches from one disc to the other within 60 s
    q=[0,0]; back=[0,0]
    for (v0,e0,d0),(v2,e2,d2) in zip(E,E[1:]):
        if 0<=v2-e0<=60*F and st[v2]>0:
            (q if d2!=d0 else back)[0 if st[v2]==d2 else 1]+=1
    R['switch']=tuple(q); R['back']=tuple(back)
    # after the disc has stopped under it: the fly leaves within 60 s; where does it go within the next 60 s?
    af=[0,0,0]
    sw=np.flatnonzero(np.diff(st)!=0)+1
    for t in sw:
        if st[t]==0 or st[t-1]==0: continue
        for v0,e0,d0 in E:
            if v0<t-25 and e0>t and e0<t+300 and st[t-1]==d0:
                nx=[e for e in E if e[0]>=e0 and e[0]<=e0+300]
                if not nx: af[2]+=1
                elif nx[0][2]==d0: af[0]+=1
                else: af[1]+=1
                break
    R['after stop']=tuple(af); return R
if __name__=='__main__':
    with ProcessPoolExecutor(12) as ex: C=list(ex.map(one,[m for m in base.M if m['n']!=60]))
    V=json.load(open(OUT+'/visits.json')); T=np.array([v['tot'] for v in V]); S=T[:,0]/(T[:,0]+T[:,1]); p=np.array([v['p6'] for v in V])
    G={'all 60':np.ones(60,bool),'favour':(S>.5)&(p<.05),'avoid':(S<.5)&(p<.05)}
    for nm,g in G.items():
        print('==',nm,g.sum())
        for k in ('arrive','approach','ctl quarter','ctl half','ctl 3 periods','ctl 10.25 periods','switch','back'):
            c=np.array([x[k] for x in C],float)[g]; q=c.sum(1)>=5; sh=c[q,0]/c[q].sum(1); print('   %-18s share to turning: median %.3f pooled %.3f n %d, flies above .5 %d of %d, p %.2g'%(k,np.median(sh),c[:,0].sum()/c.sum(),c.sum(),(sh>.5).sum(),q.sum(),wilcoxon(sh-.5).pvalue))
        a=np.array([x['on turn'] for x in C],float)[g].sum(0); b=np.array([x['on still'] for x in C],float)[g].sum(0); print('   of approaches, on the disc within 30 s: turning %d of %d (%.2f), still %d of %d (%.2f)'%(a[0],a[1],a[0]/a[1],b[0],b[1],b[0]/b[1]))
        z=np.array([x['after stop'] for x in C]).sum(0) if nm=='all 60' else np.array([x['after stop'] for x in C])[g].sum(0); print('   disc stopped, fly left within 60 s, next within 60 s: same disc (now still) %d, other disc (now turning) %d, neither %d'%tuple(z))
    json.dump(C,open(OUT+'/approach.json','w'))
