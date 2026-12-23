import os; OUT=os.environ.get('FLIES','.')      # folder with the extracted flies
import numpy as np,json
from concurrent.futures import ProcessPoolExecutor
from scipy.stats import wilcoxon
import base,visits
F=5
def one(m,shift=0):
    x,y,a,b=base.load(m['n']); st=np.roll(visits.fill(base.state(base.smooth(a),base.smooth(b))),shift); E=[]
    for d,k in ((1,'disk1'),(2,'disk2')):
        c=m['roi'][k]; r=np.hypot(x-c[0],y-c[1]); _,vs,ve=visits.visits(r,117,123); E+=[(int(i),int(j),d) for i,j in zip(vs,ve)]
    E.sort(); R={}
    for mn in (0,10):
      o=[0,0,0,0]    # left a still disc: next other(turning), next same(still); left a turning disc: next other(still), next same(turning)
      ee=[e for e in E if e[1]-e[0]>=mn*F]
      for (v0,e0,d0),(v2,e2,d2) in zip(ee,ee[1:]):
        if 0<=v2-e0<=60*F and st[min(e0,len(st)-1)]>0 and st[v2]==st[min(e0,len(st)-1)]:
            o[(2 if st[v2]==d0 else 0)+(0 if d2!=d0 else 1)]+=1
      R[mn]=o
    return R
def job(a): return one(*a)
if __name__=='__main__':
    V=json.load(open(OUT+'/visits.json')); T=np.array([v['tot'] for v in V]); S=T[:,0]/(T[:,0]+T[:,1]); p=np.array([v['p6'] for v in V]); MM=[m for m in base.M if m['n']!=60]
    G={'all 60':np.ones(60,bool),'favour':(S>.5)&(p<.05),'neither':p>=.05,'avoid':(S<.5)&(p<.05)}
    with ProcessPoolExecutor(12) as ex:
        for sh in (0,1505,752):
            C=list(ex.map(job,[(m,sh) for m in MM])); print('### signal moved by',sh)
            for mn in (0,10):
                for nm,g in G.items():
                    c=np.array([x[mn] for x in C],float)[g]; q=(c[:,:2].sum(1)>=8)&(c[:,2:].sum(1)>=8); a=c[q,0]/c[q,:2].sum(1); b=c[q,2]/c[q,2:].sum(1)
                    if q.sum()<5: print('  stays >=%2d s %-8s too few'%(mn,nm)); continue
                    print('  stays >=%2d s %-8s goes over to the other disc, when that one turns %.3f, when it stands still %.3f (medians, %d flies); more to turning: %d, p %.2g'%(mn,nm,np.median(a),np.median(b),q.sum(),(a>b).sum(),wilcoxon(a-b).pvalue))
